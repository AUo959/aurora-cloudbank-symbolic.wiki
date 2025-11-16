# Dashboard API Reference

Complete REST API documentation for Aurora CloudBank Symbolic's Synergy Dashboard monitoring system.

## 🌟 Overview

The Synergy Dashboard API provides 6 primary endpoints for real-time monitoring:

```
┌─────────────────────────────────────────────────┐
│         Synergy Dashboard API Routes             │
├─────────────────────────────────────────────────┤
│                                                 │
│  GET /api/synergy/components                    │
│  └─ List all components with status             │
│                                                 │
│  GET /api/synergy/topology                      │
│  └─ Get network topology (nodes/edges)          │
│                                                 │
│  GET /api/synergy/interactions                  │
│  └─ Get interaction flows with metrics          │
│                                                 │
│  GET /api/synergy/synergy-scores                │
│  └─ Get component pair synergy scores           │
│                                                 │
│  GET /api/synergy/metrics                       │
│  └─ Get aggregated system metrics               │
│                                                 │
│  GET /api/synergy/health                        │
│  └─ Health check for dashboard API              │
│                                                 │
└─────────────────────────────────────────────────┘
```

**Base URL:** `http://localhost:8000`

**DLP Tracking:** All responses include context tags for data lineage protocol:
- `synergy_dashboard_components`
- `synergy_dashboard_topology`
- `synergy_dashboard_interactions`
- `synergy_dashboard_synergy_scores`
- `synergy_dashboard_metrics`

## 📋 Components API

### **GET /api/synergy/components**

Get all registered R-2 agent components with real-time status.

**Query Parameters:**
- `status_filter` (optional): Filter by status (`active`, `degraded`, or `offline`)

**Example Request:**
```bash
# Get all components
curl http://localhost:8000/api/synergy/components

# Get only active components
curl "http://localhost:8000/api/synergy/components?status_filter=active"
```

**Response (200 OK):**
```json
{
    "status": "success",
    "components": [
        {
            "id": "aumemmanager",
            "name": "AuMemManager",
            "category": "memory",
            "description": "Hierarchical quantum memory system (56,000+ capacity)",
            "status": "active",
            "health_score": 95.2,
            "resources": {
                "cpu_percent": 12.5,
                "memory_mb": 450.3
            },
            "uptime_hours": 72.5,
            "last_heartbeat": "2025-01-10T15:30:00Z"
        },
        {
            "id": "data_guardian",
            "name": "Data Guardian",
            "category": "privacy",
            "description": "PII detection and redaction system",
            "status": "active",
            "health_score": 98.7,
            "resources": {
                "cpu_percent": 8.2,
                "memory_mb": 320.1
            },
            "uptime_hours": 120.0,
            "last_heartbeat": "2025-01-10T15:30:00Z"
        }
    ],
    "dlp_context": "synergy_dashboard_components"
}
```

**Error Response (422):**
```json
{
    "detail": [
        {
            "loc": ["query", "status_filter"],
            "msg": "Invalid status filter. Must be: active, degraded, or offline",
            "type": "value_error"
        }
    ]
}
```

## 🗺️ Topology API

### **GET /api/synergy/topology**

Get complete component topology with nodes, edges, and clusters.

**Example Request:**
```bash
curl http://localhost:8000/api/synergy/topology
```

**Response (200 OK):**
```json
{
    "status": "success",
    "topology": {
        "nodes": [
            {
                "id": "aumemmanager",
                "name": "AuMemManager",
                "category": "memory",
                "health": 95.2,
                "x": 300,
                "y": 200,
                "status": "active"
            },
            {
                "id": "quantum_simulator",
                "name": "Quantum Simulator",
                "category": "compute",
                "health": 92.8,
                "x": 500,
                "y": 300,
                "status": "active"
            }
        ],
        "edges": [
            {
                "source": "aumemmanager",
                "target": "quantum_simulator",
                "weight": 0.85,
                "frequency_per_day": 1200,
                "avg_latency_ms": 45.2
            }
        ],
        "clusters": [
            {
                "id": "memory_cluster",
                "category": "memory",
                "component_ids": ["aumemmanager"],
                "centroid": {"x": 300, "y": 200}
            },
            {
                "id": "compute_cluster",
                "category": "compute",
                "component_ids": ["quantum_simulator"],
                "centroid": {"x": 500, "y": 300}
            }
        ]
    },
    "dlp_context": "synergy_dashboard_topology"
}
```

## 🔄 Interactions API

### **GET /api/synergy/interactions**

Get component interaction flows with metrics.

**Query Parameters:**
- `component_id` (optional): Filter by component ID

**Example Request:**
```bash
# All interactions
curl http://localhost:8000/api/synergy/interactions

# Interactions for specific component
curl "http://localhost:8000/api/synergy/interactions?component_id=aumemmanager"
```

**Response (200 OK):**
```json
{
    "status": "success",
    "interactions": [
        {
            "source": "aumemmanager",
            "target": "quantum_simulator",
            "interaction_type": "memory_access",
            "metrics": {
                "frequency_per_day": 1200,
                "avg_latency_ms": 45.2,
                "p95_latency_ms": 78.5,
                "p99_latency_ms": 120.3,
                "success_rate": 0.987,
                "data_volume_mb": 2500
            },
            "last_interaction": "2025-01-10T15:29:45Z"
        },
        {
            "source": "data_guardian",
            "target": "aumemmanager",
            "interaction_type": "pii_scan",
            "metrics": {
                "frequency_per_day": 800,
                "avg_latency_ms": 32.1,
                "p95_latency_ms": 55.0,
                "p99_latency_ms": 82.0,
                "success_rate": 0.995,
                "data_volume_mb": 1200
            },
            "last_interaction": "2025-01-10T15:30:00Z"
        }
    ],
    "dlp_context": "synergy_dashboard_interactions"
}
```

## 📊 Synergy Scores API

### **GET /api/synergy/synergy-scores**

Get synergy scores for component pairs with optimization opportunities.

**Example Request:**
```bash
curl http://localhost:8000/api/synergy/synergy-scores
```

**Response (200 OK):**
```json
{
    "status": "success",
    "synergy_scores": [
        {
            "component_a": "aumemmanager",
            "component_b": "quantum_simulator",
            "score": 0.85,
            "level": "full_integration",
            "trend": "increasing",
            "factors": {
                "frequency": 0.90,
                "latency": 0.82,
                "success_rate": 0.83
            },
            "optimization_opportunities": [
                "Consider caching quantum results in AuMemManager to reduce latency",
                "Batch memory access requests for 15% latency improvement"
            ]
        },
        {
            "component_a": "data_guardian",
            "component_b": "dlp_tracker",
            "score": 0.62,
            "level": "partial_integration",
            "trend": "stable",
            "factors": {
                "frequency": 0.70,
                "latency": 0.55,
                "success_rate": 0.61
            },
            "optimization_opportunities": [
                "Create direct PII → DLP logging pipeline",
                "Reduce governance check overhead by 30%"
            ]
        }
    ],
    "dlp_context": "synergy_dashboard_synergy_scores"
}
```

**Integration Levels:**
- `full_integration`: Score > 0.8 (strong synergy)
- `partial_integration`: Score 0.5 - 0.8 (moderate synergy)
- `no_integration`: Score < 0.5 (weak synergy)

## 📈 Metrics API

### **GET /api/synergy/metrics**

Get aggregated dashboard metrics and system health.

**Example Request:**
```bash
curl http://localhost:8000/api/synergy/metrics
```

**Response (200 OK):**
```json
{
    "status": "success",
    "metrics": {
        "system_health": {
            "overall_health_score": 94.5,
            "active_components": 7,
            "degraded_components": 1,
            "offline_components": 0,
            "total_uptime_hours": 720.5
        },
        "resource_usage": {
            "total_cpu_percent": 45.2,
            "total_memory_mb": 3200.5,
            "avg_cpu_per_component": 6.5,
            "avg_memory_per_component": 457.2
        },
        "interactions": {
            "total_interactions_per_day": 15000,
            "avg_latency_ms": 38.5,
            "overall_success_rate": 0.992
        },
        "synergy": {
            "avg_synergy_score": 0.72,
            "full_integration_pairs": 4,
            "partial_integration_pairs": 8,
            "total_optimization_opportunities": 12
        }
    },
    "dlp_context": "synergy_dashboard_metrics"
}
```

## 🏥 Health Check API

### **GET /api/synergy/health**

Health check endpoint for the Synergy Dashboard API.

**Example Request:**
```bash
curl http://localhost:8000/api/synergy/health
```

**Response (200 OK):**
```json
{
    "status": "healthy",
    "api_version": "1.0",
    "components_registered": 8,
    "uptime_seconds": 259200,
    "last_component_update": "2025-01-10T15:30:00Z"
}
```

## 🔐 Authentication & Security

### **Rate Limiting**

All endpoints are rate-limited:
- **Default limit**: 100 requests/minute per IP
- **Burst limit**: 200 requests/minute
- **Headers**: `X-RateLimit-Remaining`, `X-RateLimit-Reset`

```bash
# Check rate limit headers
curl -I http://localhost:8000/api/synergy/components

# Response headers:
# X-RateLimit-Limit: 100
# X-RateLimit-Remaining: 97
# X-RateLimit-Reset: 1704902400
```

### **CORS Configuration**

```python
# Allowed origins
origins = [
    "http://localhost:8000",
    "http://127.0.0.1:8000",
    "https://*.aurora-cloudbank.com"
]

# Allowed methods
methods = ["GET"]

# Allowed headers
headers = ["Content-Type", "Authorization"]
```

### **Error Handling**

**Common Error Codes:**

| Code | Meaning | Example |
|------|---------|---------|
| 200 | Success | Valid request processed |
| 422 | Validation Error | Invalid query parameter |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Backend failure |
| 503 | Service Unavailable | Dashboard temporarily down |

**Error Response Format:**
```json
{
    "detail": [
        {
            "loc": ["query", "status_filter"],
            "msg": "Field required",
            "type": "missing"
        }
    ]
}
```

## 🔌 WebSocket API

### **Connection Endpoint**

**URL:** `ws://localhost:8000/ws/synergy/metrics`

**Authentication:** Token-based (optional)

```javascript
// Connect to WebSocket
const ws = new WebSocket('ws://localhost:8000/ws/synergy/metrics');

ws.onopen = () => {
    console.log('Connected to Synergy Dashboard WebSocket');
};

ws.onmessage = (event) => {
    const update = JSON.parse(event.data);
    console.log('Metrics update:', update);
    
    // Update dashboard components
    updateHealthScores(update.health_metrics);
    updateTopology(update.topology_changes);
};

ws.onerror = (error) => {
    console.error('WebSocket error:', error);
};

ws.onclose = () => {
    console.log('WebSocket connection closed');
    // Implement reconnection logic
};
```

### **Message Format**

```json
{
    "timestamp": "2025-01-10T15:30:00Z",
    "update_type": "health_metrics",
    "data": {
        "component_id": "aumemmanager",
        "health_score": 95.2,
        "cpu_percent": 12.5,
        "memory_mb": 450.3
    }
}
```

## 📚 Python Client Example

```python
import httpx
import asyncio

class SynergyDashboardClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.client = httpx.AsyncClient()
    
    async def get_components(self, status_filter: str = None):
        """Get all components with optional status filter."""
        params = {}
        if status_filter:
            params['status_filter'] = status_filter
        
        response = await self.client.get(
            f"{self.base_url}/api/synergy/components",
            params=params
        )
        return response.json()
    
    async def get_topology(self):
        """Get component topology."""
        response = await self.client.get(
            f"{self.base_url}/api/synergy/topology"
        )
        return response.json()
    
    async def get_synergy_scores(self):
        """Get component synergy scores."""
        response = await self.client.get(
            f"{self.base_url}/api/synergy/synergy-scores"
        )
        return response.json()
    
    async def close(self):
        await self.client.aclose()

# Usage
async def main():
    client = SynergyDashboardClient()
    
    # Get active components
    components = await client.get_components(status_filter='active')
    print(f"Active components: {len(components['components'])}")
    
    # Get topology
    topology = await client.get_topology()
    print(f"Nodes: {len(topology['topology']['nodes'])}")
    
    await client.close()

asyncio.run(main())
```

## 📚 Related Pages

- [[Dashboard-Overview]] - Dashboard introduction
- [[Real-Time-Metrics]] - Metrics collection
- [[Visualization-Components]] - Chart and graph components
