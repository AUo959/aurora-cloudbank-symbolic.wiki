# Unified AI Interface

Aurora's **Unified AI Interface** provides a single consistent API for interacting with multiple AI models (Claude Sonnet 4, GPT-4, local models) with automatic fallback chains, cost tracking, and response optimization.

## 🌟 Overview

The Unified AI Interface enables:

- **Multi-Model Support**: Claude, GPT-4, GPT-3.5-Turbo, local models
- **Automatic Fallback**: Chain models for reliability
- **Cost Tracking**: Per-request cost analytics
- **Response Caching**: Reduce redundant API calls
- **Rate Limiting**: Manage API quotas
- **Streaming Support**: Real-time streaming responses

```
┌──────────────────────────────────────────────────────────┐
│              Unified AI Interface                         │
│         (src/integrations/chatgpt_agent_mode.py)          │
└───────────────┬──────────────────────────────────────────┘
                │
    ┌───────────┼───────────┬───────────┐
    │           │           │           │
┌───▼────┐ ┌───▼────┐ ┌───▼────┐ ┌───▼────┐
│Claude  │ │GPT-4   │ │GPT-3.5 │ │ Local  │
│Sonnet 4│ │        │ │Turbo   │ │Models  │
└────────┘ └────────┘ └────────┘ └────────┘
```

## 🚀 Quick Start

### **Basic Completion**

```python
from src.integrations.chatgpt_agent_mode import ChatGPTAgentModeIntegration

# Initialize interface
ai_interface = ChatGPTAgentModeIntegration()

# Send message
response = await ai_interface.send_message(
    message="Explain quantum entanglement",
    model="claude-sonnet-4",
    max_tokens=500
)

print(response["content"])
print(f"Tokens used: {response['usage']['total_tokens']}")
print(f"Cost: ${response['cost']:.4f}")
```

### **With Fallback Chain**

```python
# Automatically falls back to GPT-4 if Claude fails
response = await ai_interface.send_message_with_fallback(
    message="Analyze this dataset",
    primary_model="claude-sonnet-4",
    fallback_models=["gpt-4", "gpt-3.5-turbo"],
    max_tokens=1000
)

print(f"Model used: {response['model_used']}")
print(f"Fallback triggered: {response['fallback_triggered']}")
```

## 🤖 Supported Models

### **Claude (Anthropic)**

```python
# Claude Sonnet 4 (latest)
response = await ai_interface.send_message(
    message="Your prompt",
    model="claude-sonnet-4",
    max_tokens=8192,
    temperature=0.7
)

# Configuration
# - Context Window: 200k tokens
# - Max Output: 8192 tokens
# - Cost: $3.00 / 1M input tokens, $15.00 / 1M output tokens
# - Best for: Complex reasoning, long documents
```

### **GPT-4 (OpenAI)**

```python
# GPT-4 Turbo
response = await ai_interface.send_message(
    message="Your prompt",
    model="gpt-4-turbo",
    max_tokens=4096,
    temperature=0.7
)

# Configuration
# - Context Window: 128k tokens
# - Max Output: 4096 tokens
# - Cost: $10.00 / 1M input tokens, $30.00 / 1M output tokens
# - Best for: General-purpose, vision tasks
```

### **GPT-3.5-Turbo (OpenAI)**

```python
# GPT-3.5-Turbo (cost-effective)
response = await ai_interface.send_message(
    message="Your prompt",
    model="gpt-3.5-turbo",
    max_tokens=2048,
    temperature=0.7
)

# Configuration
# - Context Window: 16k tokens
# - Max Output: 4096 tokens
# - Cost: $0.50 / 1M input tokens, $1.50 / 1M output tokens
# - Best for: Simple tasks, high volume
```

### **Local Models**

```python
# Local model (no API cost)
response = await ai_interface.send_message(
    message="Your prompt",
    model="local-llama-3",
    max_tokens=2048
)

# Configuration
# - Context Window: Model dependent
# - Max Output: Model dependent
# - Cost: $0 (compute cost only)
# - Best for: Privacy-sensitive tasks, offline operation
```

## 🔄 Fallback Chains

### **Automatic Fallback**

```python
from src.integrations.fallback_chain import FallbackChain

# Define fallback sequence
chain = FallbackChain([
    {"model": "claude-sonnet-4", "max_retries": 2},
    {"model": "gpt-4-turbo", "max_retries": 2},
    {"model": "gpt-3.5-turbo", "max_retries": 3}
])

# Execute with automatic fallback
response = await chain.execute(
    message="Complex analytical task",
    max_tokens=2000
)

# Fallback automatically triggered on:
# - Rate limit errors (429)
# - Timeout errors
# - Model unavailable errors
# - Context length exceeded
```

### **Cost-Optimized Fallback**

```python
# Use cheapest available model first
chain = FallbackChain([
    {"model": "gpt-3.5-turbo", "max_retries": 2},
    {"model": "gpt-4-turbo", "max_retries": 2},
    {"model": "claude-sonnet-4", "max_retries": 1}
])

response = await chain.execute(message="Simple query")

# Falls back to more expensive models only if cheaper ones fail
```

### **Quality-Prioritized Fallback**

```python
# Use best model first, fall back to cheaper options
chain = FallbackChain([
    {"model": "claude-sonnet-4", "max_retries": 1},
    {"model": "gpt-4-turbo", "max_retries": 1},
    {"model": "gpt-3.5-turbo", "max_retries": 3}
])

response = await chain.execute(
    message="Critical analysis requiring high quality"
)
```

### **Custom Fallback Logic**

```python
# Custom fallback conditions
def should_fallback(response, error):
    """Custom logic to determine if fallback needed."""
    if error:
        return True  # Always fallback on error
    
    # Fallback if response quality too low
    if response.get("quality_score", 1.0) < 0.7:
        return True
    
    return False

chain = FallbackChain(
    models=[...],
    fallback_condition=should_fallback
)
```

## 💰 Cost Tracking

### **Per-Request Cost**

```python
response = await ai_interface.send_message(
    message="Analyze this data",
    model="claude-sonnet-4"
)

# Cost breakdown
print(f"Input tokens: {response['usage']['input_tokens']}")
print(f"Output tokens: {response['usage']['output_tokens']}")
print(f"Input cost: ${response['cost_breakdown']['input_cost']:.4f}")
print(f"Output cost: ${response['cost_breakdown']['output_cost']:.4f}")
print(f"Total cost: ${response['cost']:.4f}")
```

### **Session Cost Tracking**

```python
# Track costs across session
session = ai_interface.create_session()

response1 = await session.send_message("Query 1")
response2 = await session.send_message("Query 2")
response3 = await session.send_message("Query 3")

# Get session totals
session_stats = session.get_stats()
print(f"Total messages: {session_stats['message_count']}")
print(f"Total tokens: {session_stats['total_tokens']}")
print(f"Total cost: ${session_stats['total_cost']:.2f}")
```

### **Budget Limits**

```python
# Set budget limit
ai_interface.set_budget_limit(max_cost_usd=10.0)

try:
    response = await ai_interface.send_message(
        message="Expensive query",
        model="gpt-4-turbo"
    )
except BudgetExceededError as e:
    print(f"Budget exceeded: ${e.current_cost:.2f} / ${e.budget_limit:.2f}")
```

### **Cost Analytics**

```python
# Get cost analytics
analytics = ai_interface.get_cost_analytics(
    start_date="2025-11-01",
    end_date="2025-11-16"
)

print(f"Total requests: {analytics['total_requests']}")
print(f"Total cost: ${analytics['total_cost']:.2f}")
print(f"Average cost per request: ${analytics['avg_cost_per_request']:.4f}")

# Cost by model
for model, cost in analytics['cost_by_model'].items():
    print(f"{model}: ${cost:.2f}")
```

## 📦 Response Caching

### **Enable Caching**

```python
# Cache responses for repeated queries
ai_interface.enable_caching(
    ttl_seconds=3600,  # 1 hour cache
    max_cache_size_mb=100
)

# First request - hits API
response1 = await ai_interface.send_message(
    message="What is quantum computing?",
    cache_key="quantum_computing_intro"
)

# Second request - returns from cache (no API call)
response2 = await ai_interface.send_message(
    message="What is quantum computing?",
    cache_key="quantum_computing_intro"
)

print(f"Cache hit: {response2['from_cache']}")
print(f"Cost: ${response2['cost']:.4f}")  # $0.00 for cache hit
```

### **Cache Management**

```python
# Clear specific cache entry
ai_interface.clear_cache(cache_key="quantum_computing_intro")

# Clear all cache
ai_interface.clear_all_cache()

# Get cache stats
cache_stats = ai_interface.get_cache_stats()
print(f"Cache hits: {cache_stats['hits']}")
print(f"Cache misses: {cache_stats['misses']}")
print(f"Hit rate: {cache_stats['hit_rate']:.1%}")
print(f"Cache size: {cache_stats['size_mb']:.2f} MB")
```

## 🌊 Streaming Responses

### **Stream Completions**

```python
# Stream response tokens as they arrive
async for chunk in ai_interface.stream_message(
    message="Write a long essay about AI",
    model="claude-sonnet-4"
):
    print(chunk["content"], end="", flush=True)

print("\n\n--- Stream complete ---")
print(f"Total tokens: {chunk['usage']['total_tokens']}")
print(f"Cost: ${chunk['cost']:.4f}")
```

### **Stream with Status Updates**

```python
async for chunk in ai_interface.stream_message_with_status(
    message="Complex analysis task"
):
    if chunk["type"] == "status":
        print(f"Status: {chunk['status']}")
    elif chunk["type"] == "content":
        print(chunk["content"], end="", flush=True)
    elif chunk["type"] == "complete":
        print(f"\n\nCompleted in {chunk['duration_ms']}ms")
```

## ⚙️ Advanced Configuration

### **Rate Limiting**

```python
# Configure rate limits
ai_interface.configure_rate_limits(
    requests_per_minute=60,
    tokens_per_minute=100000,
    burst_allowance=10
)

# Automatic rate limit handling with backoff
response = await ai_interface.send_message_with_rate_limit(
    message="Your query",
    max_retries=3,
    backoff_factor=2.0
)
```

### **Retry Configuration**

```python
from src.integrations.retry_config import RetryConfig

# Custom retry configuration
retry_config = RetryConfig(
    max_retries=5,
    backoff_strategy="exponential",  # or "linear", "fixed"
    initial_delay_seconds=1.0,
    max_delay_seconds=60.0,
    retry_on_errors=["timeout", "rate_limit", "server_error"]
)

ai_interface.set_retry_config(retry_config)
```

### **Timeout Configuration**

```python
# Set request timeouts
ai_interface.configure_timeouts(
    connect_timeout_seconds=10.0,
    read_timeout_seconds=60.0,
    total_timeout_seconds=120.0
)
```

## 📊 Monitoring & Metrics

### **Request Metrics**

```python
# Get detailed metrics
metrics = ai_interface.get_metrics()

print(f"Total requests: {metrics['total_requests']}")
print(f"Successful requests: {metrics['successful_requests']}")
print(f"Failed requests: {metrics['failed_requests']}")
print(f"Success rate: {metrics['success_rate']:.1%}")
print(f"Average latency: {metrics['avg_latency_ms']:.0f}ms")
print(f"P95 latency: {metrics['p95_latency_ms']:.0f}ms")
```

### **Model Performance Comparison**

```python
# Compare model performance
comparison = ai_interface.compare_models(
    models=["claude-sonnet-4", "gpt-4-turbo", "gpt-3.5-turbo"],
    metrics=["latency", "cost", "quality"]
)

for model, stats in comparison.items():
    print(f"\n{model}:")
    print(f"  Avg latency: {stats['avg_latency_ms']}ms")
    print(f"  Avg cost: ${stats['avg_cost']:.4f}")
    print(f"  Quality score: {stats['quality_score']:.2f}")
```

## 📚 Related Pages

- [[Fallback-Chains]] - Fallback strategy details
- [[Cost-Analytics]] - Cost tracking and analysis
- [[Models]] - Model capabilities and comparison
- [[API-Catalog]] - Complete API reference

## 🎓 Next Steps

1. Study [[Fallback-Chains]] for reliability patterns
2. Review [[Cost-Analytics]] for budget management
3. Explore [[Models]] for model selection guidance
4. Check [[API-Catalog]] for all endpoints
