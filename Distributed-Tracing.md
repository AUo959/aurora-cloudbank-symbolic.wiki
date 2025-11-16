# Distributed Tracing

Comprehensive guide to OpenTelemetry-based distributed tracing in Aurora CloudBank Symbolic, enabling end-to-end request visibility across microservices and external systems.

## 🌟 Overview

Distributed tracing tracks requests as they flow through multiple services, providing:
- **Request flow visualization**: See the complete path of a request
- **Performance bottleneck identification**: Find slow operations
- **Error diagnosis**: Pinpoint failure locations
- **Dependency mapping**: Understand service relationships
- **Latency analysis**: Identify optimization opportunities

```
User Request
    │
    ├─ FastAPI Gateway (50ms)
    │   ├─ Auth Middleware (10ms)
    │   ├─ Rate Limiter (5ms)
    │   └─ Router (2ms)
    │
    ├─ Memory Service (200ms)
    │   ├─ Validation (15ms)
    │   ├─ Quantum State Creation (80ms)
    │   ├─ Database Insert (95ms)
    │   └─ Index Update (10ms)
    │
    ├─ Quantum Service (150ms)
    │   ├─ Circuit Compilation (40ms)
    │   ├─ Backend Selection (5ms)
    │   └─ Execution (105ms)
    │
    └─ AI Service (300ms)
        ├─ Token Counting (5ms)
        ├─ Model API Call (285ms)
        └─ Response Processing (10ms)
```

## 🚀 Quick Start

### **Basic Instrumentation**

```python
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter

# Initialize tracer provider
provider = TracerProvider()
trace.set_tracer_provider(provider)

# Configure OTLP exporter (sends to collector)
otlp_exporter = OTLPSpanExporter(
    endpoint="http://localhost:4317",
    insecure=True  # Use TLS in production
)

# Add batch processor for efficient export
provider.add_span_processor(BatchSpanProcessor(otlp_exporter))

# Get tracer
tracer = trace.get_tracer(__name__)
```

### **Creating Spans**

```python
# Manual span creation
def process_data(data: dict):
    with tracer.start_as_current_span("process_data") as span:
        # Add attributes
        span.set_attribute("data.size", len(data))
        span.set_attribute("data.type", type(data).__name__)
        
        # Process data
        result = transform(data)
        
        # Add result attributes
        span.set_attribute("result.size", len(result))
        return result
```

### **Async Spans**

```python
async def fetch_data(url: str):
    with tracer.start_as_current_span("fetch_data") as span:
        span.set_attribute("http.url", url)
        
        async with httpx.AsyncClient() as client:
            response = await client.get(url)
            
        span.set_attribute("http.status_code", response.status_code)
        return response.json()
```

## 🏗️ Architecture

### **OpenTelemetry Components**

```
┌─────────────────────────────────────────────────────────┐
│                  Application Code                        │
│  ┌────────────────────────────────────────────────┐    │
│  │         Instrumentation Libraries              │    │
│  │  (FastAPI, HTTPX, SQLAlchemy, Redis, etc.)    │    │
│  └─────────────────┬──────────────────────────────┘    │
│                    │ Spans                              │
│  ┌─────────────────▼──────────────────────────────┐    │
│  │           OpenTelemetry SDK                    │    │
│  │  - TracerProvider                              │    │
│  │  - Samplers                                    │    │
│  │  - SpanProcessors                              │    │
│  └─────────────────┬──────────────────────────────┘    │
└────────────────────┼───────────────────────────────────┘
                     │ Export
     ┌───────────────▼───────────────┐
     │  OpenTelemetry Collector      │
     │  - Receive spans (OTLP)       │
     │  - Filter & transform          │
     │  - Batch & retry               │
     └───────────────┬───────────────┘
                     │
         ┌───────────┼───────────┐
         │           │           │
    ┌────▼────┐ ┌───▼────┐ ┌───▼────┐
    │ Jaeger  │ │Zipkin  │ │Custom  │
    │ Backend │ │Backend │ │Backend │
    └─────────┘ └────────┘ └────────┘
```

### **Trace Context Propagation**

```python
# Context automatically propagates through:
# 1. Function calls (same process)
# 2. Async tasks
# 3. HTTP requests (via headers)
# 4. Message queues (via metadata)

# Example: HTTP propagation
from opentelemetry.propagate import inject, extract

# Service A: Inject context into headers
headers = {}
inject(headers)  # Adds traceparent, tracestate

response = await httpx.get("http://service-b/api", headers=headers)

# Service B: Extract context from headers
from fastapi import Request

@app.post("/api")
async def handle_request(request: Request):
    # Context automatically extracted from headers
    # This span will be a child of Service A's span
    with tracer.start_as_current_span("handle_request"):
        return process()
```

## 📊 Span Attributes

### **Standard Attributes**

```python
# HTTP spans
span.set_attribute("http.method", "POST")
span.set_attribute("http.url", "/memory/create")
span.set_attribute("http.status_code", 201)
span.set_attribute("http.user_agent", "Aurora Client 2.0")

# Database spans
span.set_attribute("db.system", "postgresql")
span.set_attribute("db.name", "aurora_memory")
span.set_attribute("db.statement", "INSERT INTO memories ...")
span.set_attribute("db.operation", "INSERT")

# RPC spans
span.set_attribute("rpc.system", "grpc")
span.set_attribute("rpc.service", "QuantumService")
span.set_attribute("rpc.method", "ExecuteCircuit")

# Messaging spans
span.set_attribute("messaging.system", "redis")
span.set_attribute("messaging.destination", "quantum_jobs")
span.set_attribute("messaging.operation", "publish")
```

### **Aurora-Specific Attributes**

```python
# Memory operations
span.set_attribute("aurora.memory_id", "mem_abc123")
span.set_attribute("aurora.memory_tier", "ACTIVE")
span.set_attribute("aurora.memory_size_bytes", 2048)
span.set_attribute("aurora.quantum_enabled", True)

# Quantum operations
span.set_attribute("aurora.quantum_backend", "qiskit")
span.set_attribute("aurora.num_qubits", 5)
span.set_attribute("aurora.circuit_depth", 12)
span.set_attribute("aurora.shots", 1024)

# AI operations
span.set_attribute("aurora.ai_model", "claude-sonnet-4")
span.set_attribute("aurora.input_tokens", 1500)
span.set_attribute("aurora.output_tokens", 800)
span.set_attribute("aurora.cost_usd", 0.0375)

# DLP tracking
span.set_attribute("aurora.dlp_tag", "export_2025_001")
span.set_attribute("aurora.t1_anchor", "42")
span.set_attribute("aurora.srb_boundary", "1337")
```

## 🔍 Auto-Instrumentation

### **FastAPI Instrumentation**

```python
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

# Automatically instrument all FastAPI routes
FastAPIInstrumentor.instrument_app(app)

# Creates spans for:
# - All HTTP requests
# - Middleware execution
# - Exception handling
# - Response serialization

@app.post("/memory/create")
async def create_memory(data: MemoryCreate):
    # Span automatically created: "POST /memory/create"
    return await memory_manager.create_memory(data)
```

### **HTTPX Instrumentation**

```python
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor

# Automatically instrument HTTPX clients
HTTPXClientInstrumentor().instrument()

# All HTTP calls automatically traced
async with httpx.AsyncClient() as client:
    response = await client.get("https://api.example.com/data")
    # Span: "GET https://api.example.com/data"
```

### **SQLAlchemy Instrumentation**

```python
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor

# Instrument database engine
engine = create_async_engine("postgresql://...")
SQLAlchemyInstrumentor().instrument(engine=engine)

# All queries automatically traced
async with session.begin():
    result = await session.execute(
        select(Memory).where(Memory.id == memory_id)
    )
    # Span: "SELECT memories WHERE id = ?"
```

## 📈 Sampling Strategies

### **Probability Sampling**

```python
from opentelemetry.sdk.trace.sampling import TraceIdRatioBased

# Sample 10% of traces
sampler = TraceIdRatioBased(0.1)

provider = TracerProvider(sampler=sampler)
```

### **Parent-Based Sampling**

```python
from opentelemetry.sdk.trace.sampling import ParentBased, ALWAYS_ON

# Always sample if parent was sampled
sampler = ParentBased(
    root=TraceIdRatioBased(0.1),  # 10% for root spans
    remote_parent_sampled=ALWAYS_ON,  # Keep distributed traces intact
    remote_parent_not_sampled=ALWAYS_OFF
)
```

### **Custom Sampling**

```python
from opentelemetry.sdk.trace.sampling import Sampler, Decision

class CustomSampler(Sampler):
    def should_sample(self, parent_context, trace_id, name, kind, attributes, links):
        # Always sample errors
        if attributes and attributes.get("error") is True:
            return Decision.RECORD_AND_SAMPLE
        
        # Always sample slow operations
        if name.startswith("slow_"):
            return Decision.RECORD_AND_SAMPLE
        
        # Sample 10% of normal operations
        if trace_id % 10 == 0:
            return Decision.RECORD_AND_SAMPLE
        
        return Decision.DROP

provider = TracerProvider(sampler=CustomSampler())
```

## 🎯 Advanced Patterns

### **Span Events**

```python
# Add timestamped events to spans
with tracer.start_as_current_span("complex_operation") as span:
    span.add_event("validation_started")
    
    validate_input()
    span.add_event("validation_completed", {"records": 100})
    
    process_data()
    span.add_event("processing_completed", {"processed": 100})
    
    save_results()
    span.add_event("save_completed")
```

### **Span Links**

```python
# Link related traces (e.g., batch processing)
from opentelemetry.trace import Link

# Create span with links to batch items
item_contexts = [item.trace_context for item in batch]
links = [Link(ctx) for ctx in item_contexts]

with tracer.start_as_current_span("process_batch", links=links) as span:
    # This span is linked to all item traces
    process(batch)
```

### **Error Recording**

```python
from opentelemetry.trace import Status, StatusCode

with tracer.start_as_current_span("risky_operation") as span:
    try:
        result = perform_operation()
        span.set_status(Status(StatusCode.OK))
        return result
    except ValueError as e:
        # Record exception details
        span.record_exception(e)
        span.set_status(Status(StatusCode.ERROR, str(e)))
        span.set_attribute("error.type", "ValueError")
        raise
    except Exception as e:
        span.record_exception(e)
        span.set_status(Status(StatusCode.ERROR, "Unexpected error"))
        raise
```

## 🔧 Configuration

### **Environment Variables**

```bash
# Service identification
export OTEL_SERVICE_NAME=aurora-memory-service
export OTEL_SERVICE_VERSION=2.0.0

# Exporter configuration
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
export OTEL_EXPORTER_OTLP_PROTOCOL=grpc
export OTEL_EXPORTER_OTLP_INSECURE=true  # Use false with TLS

# Sampling
export OTEL_TRACES_SAMPLER=parentbased_traceidratio
export OTEL_TRACES_SAMPLER_ARG=0.1  # 10%

# Resource attributes
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment=production,service.namespace=aurora"
```

### **Programmatic Configuration**

```python
from opentelemetry.sdk.resources import Resource, SERVICE_NAME, SERVICE_VERSION

# Define service resources
resource = Resource.create({
    SERVICE_NAME: "aurora-memory-service",
    SERVICE_VERSION: "2.0.0",
    "deployment.environment": "production",
    "service.namespace": "aurora",
    "host.name": "memory-pod-1",
    "k8s.namespace": "aurora-prod",
    "k8s.pod.name": "memory-pod-1"
})

provider = TracerProvider(resource=resource)
```

## 📊 Trace Analysis

### **Latency Breakdown**

```python
# Query traces to find slow operations
# (Example using Jaeger UI)

# 1. Filter by service
service:aurora-memory-service

# 2. Filter by operation
operation:POST /memory/create

# 3. Filter by latency
duration:>500ms

# 4. Filter by errors
error:true

# 5. Combine filters
service:aurora-memory-service 
  AND operation:POST /memory/create 
  AND duration:>500ms
```

### **Critical Path Analysis**

```python
# Identify the critical path in a trace
# (longest sequential dependency chain)

# Example trace:
# A (100ms)
#   ├─ B (50ms)
#   │   └─ D (30ms)  ← Critical path
#   └─ C (20ms)

# Critical path: A → B → D (180ms total)
# Non-critical: C (runs in parallel)
```

## 📚 Related Pages

- [[R2-Telemetry]] - Overview of telemetry system
- [[Anomaly-Detection]] - Detecting trace anomalies
- [[Metrics-Dashboard]] - Visualizing traces
- [[Telemetry-API]] - Programmatic access

## 🎓 Next Steps

1. Review [[R2-Telemetry]] for system overview
2. Study [[Anomaly-Detection]] for alerting
3. Explore [[Metrics-Dashboard]] for visualization
4. Check [[Telemetry-API]] for API access
