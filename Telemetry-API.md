# Telemetry API

REST API for programmatic access to telemetry data, metrics, traces, and monitoring configuration in Aurora CloudBank Symbolic.

## 🌟 Overview

The Telemetry API provides:
- **Metrics query**: Query Prometheus metrics programmatically
- **Trace retrieval**: Fetch distributed traces by ID or criteria
- **Alert management**: Configure and manage alerts
- **Dashboard configuration**: Create and update dashboards via API
- **Real-time streaming**: WebSocket endpoints for live metrics

**Base URL**: `http://localhost:8000/telemetry`

## 🚀 Quick Start

### **Query Metrics**

```python
import httpx

# Query request rate (last 5 minutes)
async with httpx.AsyncClient() as client:
    response = await client.get(
        "http://localhost:8000/telemetry/metrics/query",
        params={
            "query": "rate(http_requests_total[5m])",
            "time": "2025-01-15T10:00:00Z"
        }
    )
    data = response.json()

# Response:
# {
#   "status": "success",
#   "data": {
#     "resultType": "vector",
#     "result": [
#       {
#         "metric": {"endpoint": "/memory/create"},
#         "value": [1705316400, "123.45"]
#       }
#     ]
#   }
# }
```

### **Retrieve Trace**

```python
# Get trace by ID
response = await client.get(
    "http://localhost:8000/telemetry/traces/abc123def456"
)
trace = response.json()

# Response includes complete trace with all spans
```

### **Configure Alert**

```python
# Create new alert rule
response = await client.post(
    "http://localhost:8000/telemetry/alerts",
    json={
        "name": "high_latency",
        "query": "histogram_quantile(0.95, http_request_duration_seconds) > 1.0",
        "duration": "5m",
        "severity": "warning",
        "annotations": {
            "summary": "High latency detected",
            "description": "P95 latency exceeds 1 second"
        }
    }
)
```

## 📊 Metrics Endpoints

### **GET /telemetry/metrics/query**

Query Prometheus metrics at a specific time.

**Parameters:**
- `query` (string, required): PromQL query
- `time` (string, optional): RFC3339 timestamp (default: now)

**Example:**
```bash
curl "http://localhost:8000/telemetry/metrics/query?query=up&time=2025-01-15T10:00:00Z"
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "resultType": "vector",
    "result": [
      {
        "metric": {
          "job": "aurora-api",
          "instance": "localhost:8000"
        },
        "value": [1705316400, "1"]
      }
    ]
  }
}
```

### **GET /telemetry/metrics/query_range**

Query metrics over a time range.

**Parameters:**
- `query` (string, required): PromQL query
- `start` (string, required): Start time (RFC3339)
- `end` (string, required): End time (RFC3339)
- `step` (string, optional): Query resolution (default: 15s)

**Example:**
```python
response = await client.get(
    "http://localhost:8000/telemetry/metrics/query_range",
    params={
        "query": "rate(http_requests_total[5m])",
        "start": "2025-01-15T00:00:00Z",
        "end": "2025-01-15T12:00:00Z",
        "step": "1m"
    }
)
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "resultType": "matrix",
    "result": [
      {
        "metric": {"endpoint": "/memory/create"},
        "values": [
          [1705276800, "120.5"],
          [1705276860, "125.3"],
          [1705276920, "130.1"]
        ]
      }
    ]
  }
}
```

### **GET /telemetry/metrics/labels**

List available metric labels.

**Parameters:**
- `match[]` (string, optional): Metric selector

**Example:**
```bash
curl "http://localhost:8000/telemetry/metrics/labels?match[]=http_requests_total"
```

**Response:**
```json
{
  "status": "success",
  "data": ["endpoint", "method", "status", "service"]
}
```

### **GET /telemetry/metrics/label/{label}/values**

List values for a specific label.

**Example:**
```bash
curl "http://localhost:8000/telemetry/metrics/label/endpoint/values"
```

**Response:**
```json
{
  "status": "success",
  "data": ["/memory/create", "/memory/search", "/quantum/execute"]
}
```

## 🔍 Traces Endpoints

### **GET /telemetry/traces/{trace_id}**

Retrieve complete trace by ID.

**Response:**
```json
{
  "trace_id": "abc123def456",
  "spans": [
    {
      "span_id": "span001",
      "parent_span_id": null,
      "name": "POST /memory/create",
      "start_time": 1705316400.123,
      "end_time": 1705316400.523,
      "duration_ms": 400,
      "attributes": {
        "http.method": "POST",
        "http.status_code": 201,
        "aurora.memory_tier": "ACTIVE"
      },
      "status": "OK"
    }
  ]
}
```

### **GET /telemetry/traces/search**

Search traces by criteria.

**Parameters:**
- `service` (string, optional): Service name
- `operation` (string, optional): Operation name
- `tag` (string, optional): Tag filter (e.g., "error=true")
- `min_duration` (string, optional): Minimum duration (e.g., "500ms")
- `max_duration` (string, optional): Maximum duration
- `start` (string, required): Start time (RFC3339)
- `end` (string, required): End time (RFC3339)
- `limit` (int, optional): Max results (default: 100)

**Example:**
```python
response = await client.get(
    "http://localhost:8000/telemetry/traces/search",
    params={
        "service": "aurora-memory",
        "operation": "POST /memory/create",
        "min_duration": "500ms",
        "start": "2025-01-15T00:00:00Z",
        "end": "2025-01-15T12:00:00Z",
        "limit": 50
    }
)
```

**Response:**
```json
{
  "traces": [
    {
      "trace_id": "abc123",
      "root_span": {
        "name": "POST /memory/create",
        "duration_ms": 523
      },
      "spans_count": 8,
      "error": false
    }
  ],
  "total": 12,
  "limit": 50
}
```

### **GET /telemetry/traces/{trace_id}/spans**

Get all spans for a trace.

**Response:**
```json
{
  "trace_id": "abc123",
  "spans": [
    {
      "span_id": "span001",
      "name": "POST /memory/create",
      "duration_ms": 523,
      "children": [
        {
          "span_id": "span002",
          "name": "validate_input",
          "duration_ms": 12
        },
        {
          "span_id": "span003",
          "name": "create_quantum_state",
          "duration_ms": 450
        }
      ]
    }
  ]
}
```

## 🔔 Alerts Endpoints

### **GET /telemetry/alerts**

List all alert rules.

**Response:**
```json
{
  "alerts": [
    {
      "id": "alert_001",
      "name": "high_latency",
      "query": "histogram_quantile(0.95, http_request_duration_seconds) > 1.0",
      "duration": "5m",
      "severity": "warning",
      "state": "inactive",
      "last_evaluation": "2025-01-15T10:00:00Z"
    }
  ]
}
```

### **POST /telemetry/alerts**

Create new alert rule.

**Request Body:**
```json
{
  "name": "high_error_rate",
  "query": "rate(http_requests_total{status=~'5..'}[5m]) > 0.05",
  "duration": "5m",
  "severity": "critical",
  "labels": {
    "team": "sre",
    "component": "api"
  },
  "annotations": {
    "summary": "High error rate detected",
    "description": "Error rate exceeds 5%",
    "runbook_url": "https://wiki.example.com/runbooks/high-error-rate"
  },
  "notification_channels": ["slack", "pagerduty"]
}
```

**Response:**
```json
{
  "id": "alert_002",
  "name": "high_error_rate",
  "created_at": "2025-01-15T10:00:00Z",
  "status": "active"
}
```

### **GET /telemetry/alerts/{alert_id}**

Get specific alert rule.

### **PUT /telemetry/alerts/{alert_id}**

Update alert rule.

### **DELETE /telemetry/alerts/{alert_id}**

Delete alert rule.

### **GET /telemetry/alerts/active**

Get currently firing alerts.

**Response:**
```json
{
  "alerts": [
    {
      "id": "alert_001",
      "name": "high_latency",
      "state": "firing",
      "started_at": "2025-01-15T09:55:00Z",
      "value": "1.25",
      "annotations": {
        "summary": "High latency detected",
        "description": "P95 latency is 1.25s"
      }
    }
  ]
}
```

## 📊 Dashboards Endpoints

### **GET /telemetry/dashboards**

List all dashboards.

**Response:**
```json
{
  "dashboards": [
    {
      "id": "dash_001",
      "uid": "aurora-overview",
      "title": "Aurora System Overview",
      "tags": ["overview", "system"],
      "created_at": "2025-01-01T00:00:00Z",
      "updated_at": "2025-01-15T10:00:00Z"
    }
  ]
}
```

### **POST /telemetry/dashboards**

Create new dashboard.

**Request Body:**
```json
{
  "title": "Custom Memory Dashboard",
  "tags": ["memory", "custom"],
  "panels": [
    {
      "title": "Memory Tier Distribution",
      "type": "graph",
      "targets": [
        {
          "expr": "aurora_memory_tier_count",
          "legendFormat": "{{tier}}"
        }
      ],
      "gridPos": {"h": 8, "w": 12, "x": 0, "y": 0}
    }
  ]
}
```

### **GET /telemetry/dashboards/{dashboard_id}**

Get dashboard definition.

### **PUT /telemetry/dashboards/{dashboard_id}**

Update dashboard.

### **DELETE /telemetry/dashboards/{dashboard_id}**

Delete dashboard.

## 🌊 Real-Time Streaming

### **WebSocket: /telemetry/stream**

Stream metrics in real-time.

**Connection:**
```python
import websockets

async with websockets.connect("ws://localhost:8000/telemetry/stream") as ws:
    # Subscribe to metrics
    await ws.send(json.dumps({
        "action": "subscribe",
        "metrics": [
            "rate(http_requests_total[1m])",
            "process_resident_memory_bytes"
        ],
        "interval": "5s"
    }))
    
    # Receive updates
    async for message in ws:
        data = json.loads(message)
        print(f"Metric: {data['metric']}, Value: {data['value']}")
```

**Message Format:**
```json
{
  "timestamp": "2025-01-15T10:00:00Z",
  "metric": "rate(http_requests_total[1m])",
  "value": 123.45,
  "labels": {"endpoint": "/memory/create"}
}
```

### **WebSocket: /telemetry/alerts/stream**

Stream alert notifications.

**Message Format:**
```json
{
  "timestamp": "2025-01-15T10:00:00Z",
  "alert_id": "alert_001",
  "name": "high_latency",
  "state": "firing",
  "value": "1.25",
  "annotations": {
    "summary": "High latency detected"
  }
}
```

## 🔧 Configuration Endpoints

### **GET /telemetry/config**

Get current telemetry configuration.

**Response:**
```json
{
  "prometheus": {
    "url": "http://prometheus:9090",
    "scrape_interval": "15s"
  },
  "jaeger": {
    "url": "http://jaeger:16686",
    "sampling_rate": 0.1
  },
  "grafana": {
    "url": "http://grafana:3000",
    "org_id": 1
  }
}
```

### **PUT /telemetry/config**

Update telemetry configuration.

### **POST /telemetry/config/test**

Test telemetry backend connectivity.

**Response:**
```json
{
  "prometheus": {"status": "ok", "latency_ms": 12},
  "jaeger": {"status": "ok", "latency_ms": 8},
  "grafana": {"status": "ok", "latency_ms": 15}
}
```

## 🔐 Authentication

### **API Key Authentication**

```python
headers = {
    "Authorization": f"Bearer {api_key}"
}

response = await client.get(
    "http://localhost:8000/telemetry/metrics/query",
    headers=headers,
    params={"query": "up"}
)
```

### **Role-Based Access**

```python
# Read-only access
GET /telemetry/metrics/*
GET /telemetry/traces/*
GET /telemetry/alerts
GET /telemetry/dashboards

# Write access (requires admin role)
POST /telemetry/alerts
PUT /telemetry/alerts/*
DELETE /telemetry/alerts/*
POST /telemetry/dashboards
PUT /telemetry/dashboards/*
```

## 📈 Rate Limiting

```
Rate Limit: 1000 requests / hour
Burst: 50 requests / minute

Headers:
  X-RateLimit-Limit: 1000
  X-RateLimit-Remaining: 987
  X-RateLimit-Reset: 1705316400
```

## 📚 Related Pages

- [[R2-Telemetry]] - Telemetry system overview
- [[Distributed-Tracing]] - Tracing details
- [[Anomaly-Detection]] - Anomaly detection
- [[Metrics-Dashboard]] - Dashboard guide

## 🎓 Next Steps

1. Review [[R2-Telemetry]] for architecture
2. Study [[Distributed-Tracing]] for trace structure
3. Explore [[Metrics-Dashboard]] for visualization
4. Check [[API-Catalog]] for other APIs
