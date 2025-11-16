# Fallback Chains

Aurora's **Fallback Chains** provide automatic failover between AI models, ensuring high reliability even when individual providers experience outages, rate limits, or errors. Chains can be optimized for cost, quality, or availability.

## 🌟 Overview

Fallback Chains enable:

- **Automatic Failover**: Switch models on error
- **Retry Logic**: Configurable backoff strategies
- **Cost Optimization**: Prefer cheaper models first
- **Quality Prioritization**: Use best models first
- **Availability Monitoring**: Track provider health
- **DLP Integration**: Maintain lineage across fallbacks

```
Request ──► Model 1 (Primary)
              │
              ├──► Success ──► Return
              │
              └──► Failure ──► Model 2 (Fallback)
                                 │
                                 ├──► Success ──► Return
                                 │
                                 └──► Failure ──► Model 3 (Final)
                                                    │
                                                    └──► Success/Error
```

## 🚀 Quick Start

### **Basic Fallback Chain**

```python
from src.integrations.fallback_chain import FallbackChain

# Define chain: Claude → GPT-4 → GPT-3.5
chain = FallbackChain([
    {"model": "claude-sonnet-4", "max_retries": 2},
    {"model": "gpt-4-turbo", "max_retries": 2},
    {"model": "gpt-3.5-turbo", "max_retries": 3}
])

# Execute with automatic fallback
response = await chain.execute(
    message="Analyze quarterly revenue trends",
    max_tokens=1500,
    context_tag="fallback_demo"
)

print(f"Model used: {response['model_used']}")
print(f"Attempts: {response['total_attempts']}")
print(f"Cost: ${response['cost']:.4f}")
```

## 🎯 Fallback Strategies

### **Quality-First Strategy**

Use best models first, fall back to cheaper options on failure.

```python
# Strategy: Best quality → Lower quality
chain = FallbackChain([
    {
        "model": "claude-sonnet-4",
        "max_retries": 1,
        "timeout_seconds": 30
    },
    {
        "model": "gpt-4-turbo",
        "max_retries": 2,
        "timeout_seconds": 45
    },
    {
        "model": "gpt-3.5-turbo",
        "max_retries": 3,
        "timeout_seconds": 60
    }
])

# Use case: Critical analysis, research tasks
response = await chain.execute(
    message="Comprehensive market analysis",
    strategy="quality_first"
)
```

**When to Use**:
- Critical business decisions
- Complex reasoning tasks
- Research and analysis
- High-value outputs

### **Cost-First Strategy**

Use cheapest models first, escalate to expensive ones only if needed.

```python
# Strategy: Cheapest → Most expensive
chain = FallbackChain([
    {
        "model": "gpt-3.5-turbo",
        "max_retries": 2
    },
    {
        "model": "gpt-4-turbo",
        "max_retries": 2
    },
    {
        "model": "claude-sonnet-4",
        "max_retries": 1
    }
])

# Use case: High-volume simple tasks
response = await chain.execute(
    message="Summarize this paragraph",
    strategy="cost_first"
)
```

**When to Use**:
- High-volume operations
- Simple tasks (summaries, translations)
- Budget-constrained environments
- Batch processing

### **Availability-First Strategy**

Prefer models with best recent uptime.

```python
# Strategy: Most reliable → Less reliable
chain = FallbackChain.from_availability_stats(
    models=["claude-sonnet-4", "gpt-4-turbo", "gpt-3.5-turbo"],
    lookback_hours=24
)

# Automatically orders by recent success rate
response = await chain.execute(message="Your query")

print(f"Model reliability: {response['model_reliability']:.1%}")
```

**When to Use**:
- Time-sensitive operations
- SLA-critical systems
- Production environments with strict uptime requirements

### **Hybrid Strategy**

Balance cost, quality, and availability.

```python
# Custom weighted scoring
chain = FallbackChain.from_hybrid_strategy(
    models=["claude-sonnet-4", "gpt-4-turbo", "gpt-3.5-turbo"],
    weights={
        "cost": 0.3,
        "quality": 0.5,
        "availability": 0.2
    }
)

response = await chain.execute(message="Your query")
```

## 🔄 Retry Configuration

### **Exponential Backoff**

```python
from src.integrations.retry_config import RetryConfig

# Exponential backoff: 1s, 2s, 4s, 8s, 16s
retry_config = RetryConfig(
    strategy="exponential",
    initial_delay_seconds=1.0,
    max_delay_seconds=30.0,
    max_retries=5,
    backoff_factor=2.0
)

chain = FallbackChain(
    models=[...],
    retry_config=retry_config
)
```

### **Linear Backoff**

```python
# Linear backoff: 2s, 4s, 6s, 8s
retry_config = RetryConfig(
    strategy="linear",
    initial_delay_seconds=2.0,
    increment_seconds=2.0,
    max_retries=4
)
```

### **Fixed Delay**

```python
# Fixed delay: 5s between each retry
retry_config = RetryConfig(
    strategy="fixed",
    delay_seconds=5.0,
    max_retries=3
)
```

### **Jittered Backoff**

```python
# Add random jitter to prevent thundering herd
retry_config = RetryConfig(
    strategy="exponential",
    initial_delay_seconds=1.0,
    jitter=True,
    jitter_range=0.5  # ±50% random variation
)
```

## 🎛️ Error Handling

### **Retriable Errors**

```python
# Specify which errors trigger retry
chain = FallbackChain(
    models=[...],
    retriable_errors=[
        "timeout",
        "rate_limit_exceeded",
        "server_error",
        "network_error"
    ]
)
```

### **Non-Retriable Errors**

```python
# These errors skip to next model immediately
chain = FallbackChain(
    models=[...],
    non_retriable_errors=[
        "invalid_api_key",
        "content_policy_violation",
        "context_length_exceeded"
    ]
)
```

### **Custom Error Handlers**

```python
def custom_error_handler(error, attempt, model):
    """Custom logic for error handling."""
    if error.type == "rate_limit_exceeded":
        # Wait for retry-after header
        wait_time = error.retry_after or 60
        return {"action": "retry", "delay": wait_time}
    elif error.type == "context_length_exceeded":
        # Skip to next model
        return {"action": "fallback"}
    else:
        # Default retry behavior
        return {"action": "retry"}

chain = FallbackChain(
    models=[...],
    error_handler=custom_error_handler
)
```

## 📊 Monitoring & Analytics

### **Chain Execution Metrics**

```python
response = await chain.execute(message="Your query")

# Detailed execution info
print(f"Primary model: {response['primary_model']}")
print(f"Final model: {response['model_used']}")
print(f"Fallback triggered: {response['fallback_triggered']}")
print(f"Total attempts: {response['total_attempts']}")
print(f"Total latency: {response['total_latency_ms']}ms")

# Per-model attempts
for attempt in response['attempts']:
    print(f"\n{attempt['model']}:")
    print(f"  Status: {attempt['status']}")
    print(f"  Latency: {attempt['latency_ms']}ms")
    print(f"  Error: {attempt.get('error', 'None')}")
```

### **Chain Performance**

```python
# Get chain statistics
stats = chain.get_stats()

print(f"Total executions: {stats['total_executions']}")
print(f"Fallback rate: {stats['fallback_rate']:.1%}")
print(f"Success rate: {stats['success_rate']:.1%}")
print(f"Average attempts: {stats['avg_attempts']:.2f}")

# Per-model success rates
for model, model_stats in stats['model_stats'].items():
    print(f"\n{model}:")
    print(f"  Attempts: {model_stats['attempts']}")
    print(f"  Successes: {model_stats['successes']}")
    print(f"  Success rate: {model_stats['success_rate']:.1%}")
```

### **Cost Analysis**

```python
# Analyze fallback costs
cost_analysis = chain.analyze_costs(
    period_days=30
)

print(f"Total cost: ${cost_analysis['total_cost']:.2f}")
print(f"Cost saved by fallbacks: ${cost_analysis['fallback_savings']:.2f}")

# Cost by model
for model, cost in cost_analysis['cost_by_model'].items():
    print(f"{model}: ${cost:.2f} ({cost/cost_analysis['total_cost']:.1%})")
```

## 🔧 Advanced Features

### **Conditional Fallback**

```python
def should_fallback(response, error):
    """Custom fallback logic."""
    # Always fallback on error
    if error:
        return True
    
    # Fallback if response quality low
    if response.get("confidence_score", 1.0) < 0.7:
        return True
    
    # Fallback if response too short
    if len(response.get("content", "")) < 100:
        return True
    
    return False

chain = FallbackChain(
    models=[...],
    fallback_condition=should_fallback
)
```

### **Response Validation**

```python
def validate_response(response):
    """Validate response before accepting."""
    # Check for required fields
    if "data" not in response:
        return False, "Missing 'data' field"
    
    # Check data quality
    if response["data"]["quality_score"] < 0.8:
        return False, "Quality score too low"
    
    return True, "Valid"

chain = FallbackChain(
    models=[...],
    response_validator=validate_response
)
```

### **Circuit Breaker**

```python
from src.integrations.circuit_breaker import CircuitBreaker

# Automatically disable failing models
breaker = CircuitBreaker(
    failure_threshold=5,  # Open after 5 failures
    timeout_seconds=60,    # Stay open for 60s
    half_open_requests=3   # Test with 3 requests
)

chain = FallbackChain(
    models=[...],
    circuit_breaker=breaker
)

# Models that fail repeatedly are temporarily disabled
```

### **Load Balancing**

```python
# Distribute load across equivalent models
chain = FallbackChain.with_load_balancing(
    model_groups=[
        # Group 1: High quality
        ["claude-sonnet-4", "gpt-4-turbo"],
        # Group 2: Fast and cheap
        ["gpt-3.5-turbo", "gpt-3.5-turbo-16k"]
    ],
    strategy="round_robin"  # or "random", "least_loaded"
)
```

## 📈 Best Practices

### **Production Configuration**

```python
# Recommended production setup
chain = FallbackChain([
    {
        "model": "claude-sonnet-4",
        "max_retries": 2,
        "timeout_seconds": 30,
        "weight": 1.0
    },
    {
        "model": "gpt-4-turbo",
        "max_retries": 2,
        "timeout_seconds": 45,
        "weight": 0.8
    },
    {
        "model": "gpt-3.5-turbo",
        "max_retries": 3,
        "timeout_seconds": 60,
        "weight": 0.5
    }
])

chain.enable_circuit_breaker(failure_threshold=5)
chain.enable_monitoring(alert_threshold=0.1)  # Alert if >10% failures
```

### **Development/Testing**

```python
# Development setup: fast feedback, detailed logs
chain = FallbackChain([
    {"model": "gpt-3.5-turbo", "max_retries": 1}
])

chain.set_log_level("DEBUG")
chain.disable_circuit_breaker()  # Always retry during development
```

### **Budget-Conscious Setup**

```python
# Minimize costs while maintaining reliability
chain = FallbackChain([
    {"model": "gpt-3.5-turbo", "max_retries": 3},
    {"model": "gpt-4-turbo", "max_retries": 1}  # Only use as last resort
])

chain.set_budget_limit(max_cost_usd=5.0)  # Hard limit
```

## 📚 Related Pages

- [[Unified-AI-Interface]] - Main AI interface
- [[Cost-Analytics]] - Cost tracking details
- [[Models]] - Model comparison
- [[API-Catalog]] - Complete API reference

## 🎓 Next Steps

1. Review [[Unified-AI-Interface]] for basic usage
2. Study [[Cost-Analytics]] for budget management
3. Explore [[Models]] for model selection
4. Check [[Monitoring-Dashboard]] for system health
