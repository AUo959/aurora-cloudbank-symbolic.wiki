# R2 Telemetry

R2 Telemetry is Aurora's distributed tracing and observability system, providing real-time insights into system behavior, performance metrics, and operational health across all components.

## 🌟 System Overview

R2 Telemetry provides:
- **Distributed Tracing**: Track requests across microservices
- **Metrics Collection**: CPU, memory, latency, throughput
- **Log Aggregation**: Centralized log management
- **Anomaly Detection**: Automatic issue identification
- **Alerting**: Real-time notifications for critical events

```
┌─────────────────────────────────────────────────────────┐
│               R2 Telemetry Architecture                  │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────┐   ┌──────────┐   ┌──────────┐           │
│  │  Memory  │   │ Quantum  │   │ AI Inter-│           │
│  │  System  │   │Simulator │   │  face    │           │
│  └────┬─────┘   └────┬─────┘   └────┬─────┘           │
│       │              │              │                   │
│       └──────────────┴──────────────┘                   │
│                      │                                   │
│              ┌───────▼────────┐                         │
│              │  Trace Context │                         │
│              │   Propagation  │                         │
│              └───────┬────────┘                         │
│                      │                                   │
│       ┌──────────────┼──────────────┐                  │
│       │              │              │                   │
│  ┌────▼─────┐   ┌───▼────┐   ┌────▼─────┐            │
│  │  Metrics │   │ Traces │   │   Logs   │            │
│  │Collector │   │Exporter│   │Aggregator│            │
│  └────┬─────┘   └───┬────┘   └────┬─────┘            │
│       │             │             │                     │
│       └─────────────┼─────────────┘                     │
│                     │                                    │
│            ┌────────▼────────┐                         │
│            │  Time Series DB │                         │
│            │  (Prometheus)   │                         │
│            └────────┬────────┘                         │
│                     │                                    │
│            ┌────────▼────────┐                         │
│            │  Visualization  │                         │
│            │    (Grafana)    │                         │
│            └─────────────────┘                         │
└─────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### **Basic Tracing**

```python
from src.monitoring.r2_telemetry import R2Telemetry, create_span

# Initialize telemetry
telemetry = R2Telemetry()

# Create a traced operation
async def process_request(request_id: str):
    with create_span("process_request", {"request_id": request_id}):
        # Your code here
        result = await do_processing()
        return result

# Spans automatically track:
# - Duration
# - Success/failure
# - Attributes
# - Parent-child relationships
```

### **Recording Metrics**

```python
from src.monitoring.r2_telemetry import record_metric

# Counter (cumulative)
record_metric("requests_total", 1, {"endpoint": "/api/memory/create"})

# Gauge (point-in-time value)
record_metric("memory_usage_bytes", 1024576, {"tier": "ACTIVE"})

# Histogram (distribution)
record_metric("request_duration_ms", 145.2, {"status": "success"})
```

### **Structured Logging**

```python
from src.monitoring.r2_telemetry import get_logger

logger = get_logger(__name__)

# Logs automatically include:
# - Trace ID (for correlation)
# - Timestamp
# - Service name
# - Environment

logger.info(
    "Memory created",
    extra={
        "memory_id": "mem_123",
        "tier": "ACTIVE",
        "size_bytes": 2048
    }
)
```

## 📊 Trace Context

### **Span Structure**

```python
@dataclass
class Span:
    """Represents a unit of work in a distributed trace"""
    
    trace_id: str       # Unique ID for entire request
    span_id: str        # Unique ID for this span
    parent_span_id: Optional[str]  # Parent span (if nested)
    
    name: str           # Operation name
    start_time: float   # Unix timestamp (seconds)
    end_time: Optional[float]
    
    attributes: Dict[str, Any]  # Metadata
    status: SpanStatus          # SUCCESS, ERROR, UNSET
    events: List[SpanEvent]     # Timestamped events
```

### **Context Propagation**

```python
# Automatic context propagation across async calls
async def parent_operation():
    with create_span("parent"):
        # Trace context automatically propagates
        await child_operation()  # Inherits trace_id

async def child_operation():
    with create_span("child"):
        # Linked to parent span
        await database_query()

# Resulting trace:
# parent (500ms)
#   └─ child (300ms)
#      └─ database_query (200ms)
```

### **Cross-Service Tracing**

```python
import httpx
from opentelemetry.propagate import inject

# Inject trace context into HTTP headers
async def call_external_service():
    headers = {}
    inject(headers)  # Adds traceparent, tracestate headers
    
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "https://external-api.example.com/data",
            headers=headers
        )
    
    return response

# External service extracts context and continues trace
```

## 📈 Metrics System

### **Metric Types**

**Counter**: Monotonically increasing value
```python
# Example: Total requests
telemetry.counter("http_requests_total", 
                  labels={"method": "POST", "endpoint": "/memory/create"})
```

**Gauge**: Point-in-time measurement
```python
# Example: Current memory usage
telemetry.gauge("memory_usage_mb", 
                value=512.5,
                labels={"tier": "ACTIVE", "node": "node1"})
```

**Histogram**: Distribution of values
```python
# Example: Request latency distribution
telemetry.histogram("http_request_duration_seconds",
                    value=0.145,
                    labels={"method": "GET", "status": "200"},
                    buckets=[0.01, 0.05, 0.1, 0.5, 1.0, 5.0])
```

**Summary**: Statistical summary (percentiles)
```python
# Example: Response size percentiles
telemetry.summary("response_size_bytes",
                  value=2048,
                  labels={"endpoint": "/quantum/simulate"})
```

### **Custom Metrics**

```python
from src.monitoring.r2_telemetry import MetricsRegistry

# Register custom metric
metrics = MetricsRegistry()

memory_operations = metrics.counter(
    "aurora_memory_operations_total",
    "Total number of memory operations",
    labels=["operation_type", "tier", "status"]
)

# Record metric
memory_operations.inc(labels={
    "operation_type": "create",
    "tier": "ACTIVE",
    "status": "success"
})

# Query metric (via Prometheus)
# aurora_memory_operations_total{operation_type="create",tier="ACTIVE",status="success"}
```

## 🔍 Distributed Tracing

### **Trace Visualization**

```
Request: POST /memory/create
Total Duration: 523ms
Status: SUCCESS

┌─ http_handler (523ms) ──────────────────────────┐
│  ├─ validate_input (12ms)                        │
│  ├─ check_permissions (45ms) ───────────┐       │
│  │   └─ database_query (38ms)           │       │
│  ├─ create_memory (420ms) ──────────────────┐   │
│  │   ├─ allocate_quantum_state (150ms)     │   │
│  │   ├─ encode_data (80ms)                 │   │
│  │   ├─ store_in_tier (180ms) ─────────┐   │   │
│  │   │   └─ database_insert (165ms)    │   │   │
│  │   └─ update_index (10ms)            │   │   │
│  └─ send_response (8ms)                │   │   │
└──────────────────────────────────────────────────┘
```

### **Span Attributes**

Standard attributes for all spans:

```python
span_attributes = {
    # Service info
    "service.name": "aurora-memory",
    "service.version": "2.0.0",
    
    # Environment
    "deployment.environment": "production",
    
    # Request info
    "http.method": "POST",
    "http.url": "/memory/create",
    "http.status_code": 201,
    
    # Aurora-specific
    "aurora.memory_tier": "ACTIVE",
    "aurora.quantum_enabled": True,
    "aurora.dlp_tag": "mem_create_2025_001"
}
```

### **Error Tracking**

```python
from src.monitoring.r2_telemetry import create_span, SpanStatus

async def risky_operation():
    with create_span("risky_operation") as span:
        try:
            result = await unsafe_call()
            span.set_status(SpanStatus.OK)
            return result
        except Exception as e:
            # Record exception in span
            span.set_status(SpanStatus.ERROR)
            span.record_exception(e)
            span.set_attribute("error.type", type(e).__name__)
            span.set_attribute("error.message", str(e))
            raise

# Traces with errors are highlighted in UI
# Alerts can trigger on error rate thresholds
```

## 📝 Log Aggregation

### **Structured Logging**

```python
import logging
from src.monitoring.r2_telemetry import setup_logging

# Configure structured logging
setup_logging(
    level=logging.INFO,
    format="json",  # JSON format for machine parsing
    include_trace_context=True
)

logger = logging.getLogger(__name__)

# Log with structured data
logger.info(
    "Memory operation completed",
    extra={
        "memory_id": "mem_abc123",
        "operation": "create",
        "tier": "ACTIVE",
        "duration_ms": 145,
        "success": True
    }
)

# Output (JSON):
# {
#   "timestamp": "2025-01-15T10:23:45.123Z",
#   "level": "INFO",
#   "message": "Memory operation completed",
#   "trace_id": "abc123...",
#   "span_id": "def456...",
#   "service": "aurora-memory",
#   "memory_id": "mem_abc123",
#   "operation": "create",
#   "tier": "ACTIVE",
#   "duration_ms": 145,
#   "success": true
# }
```

### **Log Correlation**

```python
# All logs within a traced operation automatically include trace context

async def complex_workflow(user_id: str):
    with create_span("complex_workflow", {"user_id": user_id}):
        logger.info("Starting workflow")  # Includes trace_id
        
        result1 = await step1()
        logger.info("Step 1 complete", extra={"result": result1})  # Same trace_id
        
        result2 = await step2()
        logger.info("Step 2 complete", extra={"result": result2})  # Same trace_id
        
        return combine_results(result1, result2)

# Query logs by trace_id to see complete request flow
```

## 🎯 Integration Points

### **Memory System**

```python
# Memory operations automatically traced
from modules.aumemmanager import HierarchicalMemoryManager

memory_manager = HierarchicalMemoryManager()

# Creates spans for:
# - Memory creation
# - Search operations
# - Tier migrations
# - Compression
# - Export operations

memory = await memory_manager.create_memory(
    content="Test data",
    memory_type=MemoryType.AGENT
)
# Span: "memory.create" with attributes:
#   - memory_id
#   - memory_type
#   - tier
#   - size_bytes
```

### **Quantum Simulator**

```python
from modules.quantum_simulator import QuantumOrchestrator

orchestrator = QuantumOrchestrator()

# Creates spans for:
# - Circuit compilation
# - Backend selection
# - Execution
# - Result processing

result = await orchestrator.execute_circuit(circuit)
# Span: "quantum.execute_circuit" with attributes:
#   - backend
#   - num_qubits
#   - circuit_depth
#   - shots
#   - duration_ms
```

### **AI Interface**

```python
from src.integrations.unified_ai_interface import UnifiedAIInterface

ai = UnifiedAIInterface()

# Creates spans for:
# - Model selection
# - Token counting
# - API calls
# - Fallback attempts
# - Response processing

response = await ai.send_message("Hello")
# Span: "ai.send_message" with attributes:
#   - model
#   - input_tokens
#   - output_tokens
#   - cost_usd
#   - fallback_attempts
```

## 📊 Monitoring Dashboard

### **Key Metrics**

Access via Grafana at `http://localhost:3000`:

**System Health**
- CPU utilization (per service)
- Memory usage (per service)
- Disk I/O
- Network throughput

**Request Metrics**
- Request rate (req/s)
- Latency (p50, p95, p99)
- Error rate
- Success rate

**Aurora-Specific**
- Memory tier distribution
- Quantum job queue length
- AI model usage
- DLP export volume

### **Alerting Rules**

```yaml
# Prometheus alert rules
groups:
  - name: aurora_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status="5xx"}[5m]) > 0.05
        for: 5m
        annotations:
          summary: "High error rate detected"
          
      - alert: MemoryTierFull
        expr: aurora_memory_tier_usage{tier="ACTIVE"} > 0.95
        for: 2m
        annotations:
          summary: "ACTIVE tier approaching capacity"
          
      - alert: SlowQuantumJobs
        expr: histogram_quantile(0.95, quantum_job_duration_seconds) > 30
        for: 10m
        annotations:
          summary: "Quantum jobs taking longer than expected"
```

## 🔧 Configuration

### **Environment Variables**

```bash
# Enable/disable telemetry
export AURORA_TELEMETRY_ENABLED=true

# Sampling rate (0.0-1.0)
export AURORA_TRACE_SAMPLE_RATE=1.0  # 100% in dev
# export AURORA_TRACE_SAMPLE_RATE=0.1  # 10% in production

# Export endpoints
export OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317
export OTEL_EXPORTER_OTLP_PROTOCOL=grpc

# Service identification
export OTEL_SERVICE_NAME=aurora-cloudbank
export OTEL_SERVICE_VERSION=2.0.0
export OTEL_RESOURCE_ATTRIBUTES="deployment.environment=production"
```

### **Sampling Configuration**

```python
from opentelemetry.sdk.trace.sampling import (
    ParentBased,
    TraceIdRatioBased,
    ALWAYS_ON,
    ALWAYS_OFF
)

# Production sampling: 10% of traces
sampler = ParentBased(
    root=TraceIdRatioBased(0.1),  # 10% sampling
    remote_parent_sampled=ALWAYS_ON,  # Keep distributed traces complete
    remote_parent_not_sampled=ALWAYS_OFF
)

# Development: Sample everything
sampler = ALWAYS_ON
```

## 📚 Related Pages

- [[Distributed-Tracing]] - OpenTelemetry integration
- [[Anomaly-Detection]] - Automatic issue detection
- [[Metrics-Dashboard]] - Grafana setup
- [[Telemetry-API]] - REST API reference

## 🎓 Next Steps

1. Review [[Distributed-Tracing]] for trace setup
2. Study [[Anomaly-Detection]] for alerting
3. Explore [[Metrics-Dashboard]] for visualization
4. Check [[Telemetry-API]] for programmatic access
