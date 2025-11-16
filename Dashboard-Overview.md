# Dashboard Overview

Real-time monitoring and visualization system for R-2 agent component interactions, health metrics, and integration opportunities in Aurora CloudBank Symbolic.

## 🌟 Overview

The Synergy Dashboard provides:
- **Component monitoring**: Real-time health scores and status tracking
- **Topology visualization**: Interactive network graphs of component relationships
- **Interaction flow analysis**: Communication patterns and latency monitoring
- **Synergy score metrics**: Component pair analysis and optimization opportunities
- **Real-time updates**: WebSocket-based live data streaming

```
┌──────────────────────────────────────────────────────────┐
│           Synergy Dashboard Architecture                  │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌────────────────────────────────────────────────┐     │
│  │         Component Registry                     │     │
│  │  ┌──────────────────────────────────────┐     │     │
│  │  │  Registered Components (8)           │     │     │
│  │  │  - AuMemManager (memory)             │     │     │
│  │  │  - Data Guardian (privacy)           │     │     │
│  │  │  - Insight Ledger (audit)            │     │     │
│  │  │  - Quantum Simulator (compute)       │     │     │
│  │  │  - DLP Tracker (governance)          │     │     │
│  │  │  - ChatGPT Agent Mode (ai)           │     │     │
│  │  │  - Symbolic Engine (computation)     │     │     │
│  │  │  - Thread Transfer Bridge (continuity)│    │     │
│  │  └──────────────────────────────────────┘     │     │
│  └────────────────────────────────────────────────┘     │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │         Real-Time Monitoring                   │     │
│  │  ┌─────────┬──────────┬──────────┬────────┐  │     │
│  │  │ Health  │ Resource │ Uptime   │  Last  │  │     │
│  │  │ Scores  │  Usage   │ Tracking │Heartbeat│ │     │
│  │  │ (0-100%)│ CPU/Mem  │  (days)  │  (time) │  │     │
│  │  └─────────┴──────────┴──────────┴────────┘  │     │
│  └──────────────────────────────────────────────────┘   │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │     Topology & Interaction Analysis            │     │
│  │  ┌────────────────────────────────────────┐   │     │
│  │  │  Network Graph (SVG)                   │   │     │
│  │  │  ┌───┐      ┌───┐      ┌───┐         │   │     │
│  │  │  │ A │─────→│ B │─────→│ C │         │   │     │
│  │  │  └───┘      └───┘      └───┘         │   │     │
│  │  │     ↓          ↓          ↓           │   │     │
│  │  │  Health    Latency   Frequency        │   │     │
│  │  └────────────────────────────────────────┘   │     │
│  └──────────────────────────────────────────────────┘   │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │         Web Dashboard Interface                │     │
│  │  - Component list with filtering               │     │
│  │  - Interactive topology visualization          │     │
│  │  - Synergy score heatmaps                      │     │
│  │  - Real-time metrics charts                    │     │
│  └──────────────────────────────────────────────────┘   │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### **Access Dashboard**

1. Start Aurora API server:
```bash
cd /workspaces/aurora-cloudbank-symbolic
python api/aurora_api.py
```

2. Open browser:
```
http://localhost:8000/static/synergy-dashboard.html
```

3. View real-time component status, topology, and synergy metrics

### **API Endpoints**

```bash
# Get all components with health status
curl http://localhost:8000/api/synergy/components

# Get component topology (nodes, edges, clusters)
curl http://localhost:8000/api/synergy/topology

# Get interaction flows with metrics
curl http://localhost:8000/api/synergy/interactions

# Get synergy scores and optimization opportunities
curl http://localhost:8000/api/synergy/synergy-scores

# Get aggregated metrics
curl http://localhost:8000/api/synergy/metrics
```

## 📊 Component Monitoring

### **Registered Components**

| Component | Category | Description |
|-----------|----------|-------------|
| **AuMemManager** | memory | Quantum memory management (56,000+ capacity) |
| **Data Guardian** | privacy | PII detection and redaction |
| **Insight Ledger** | audit | Cryptographic audit trail |
| **Quantum Simulator** | compute | Quantum scenario simulation |
| **DLP Tracker** | governance | Data lineage and provenance tracking |
| **ChatGPT Agent Mode** | ai_integration | Agent tool registry |
| **Symbolic Engine** | computation | Chain notation processor |
| **Thread Transfer Bridge** | continuity | Cross-thread state continuity |

### **Health Metrics**

```python
import httpx

async def get_component_health():
    """Get all component health metrics"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "http://localhost:8000/api/synergy/components"
        )
        
        components = response.json()['components']
        
        for component in components:
            print(f"{component['name']}:")
            print(f"  Status: {component['status']}")  # active, degraded, offline
            print(f"  Health: {component['health_score']:.1f}%")
            print(f"  CPU: {component['resource_usage']['cpu_percent']:.1f}%")
            print(f"  Memory: {component['resource_usage']['memory_mb']:.1f} MB")
            print(f"  Uptime: {component['uptime_hours']:.1f} hours")
            print(f"  Last heartbeat: {component['last_heartbeat']}")

await get_component_health()
```

### **Status Indicators**

- **Active** (green): Component operational, health > 80%
- **Degraded** (yellow): Component operational, health 50-80%
- **Offline** (red): Component unreachable or health < 50%

```python
# Filter components by status
response = await client.get(
    "http://localhost:8000/api/synergy/components",
    params={"status_filter": "active"}  # or "degraded", "offline"
)
```

## 🗺️ Topology Visualization

### **Network Graph Structure**

```python
async def get_topology():
    """Get component topology with nodes, edges, and clusters"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "http://localhost:8000/api/synergy/topology"
        )
        
        topology = response.json()
        
        print(f"Nodes: {len(topology['nodes'])}")
        print(f"Edges: {len(topology['edges'])}")
        print(f"Clusters: {len(topology['clusters'])}")
        
        # Analyze node connections
        for node in topology['nodes']:
            print(f"{node['id']}:")
            print(f"  Category: {node['category']}")
            print(f"  Health: {node['health']}%")
            print(f"  Connections: {node['connections']}")

await get_topology()
```

### **Topology Elements**

**Nodes** (Components):
```json
{
  "id": "aumemmanager",
  "label": "AuMemManager",
  "category": "memory",
  "health": 95.2,
  "connections": 4,
  "x": 100,
  "y": 200
}
```

**Edges** (Interactions):
```json
{
  "source": "symbolic_engine",
  "target": "aumemmanager",
  "weight": 0.85,
  "latency_ms": 12.5,
  "frequency_per_day": 1440
}
```

**Clusters** (Categories):
```json
{
  "id": "memory_cluster",
  "label": "Memory Components",
  "category": "memory",
  "member_count": 2
}
```

### **SVG Visualization**

The dashboard generates interactive SVG topology:
- **Node size**: Proportional to health score
- **Node color**: Category-based (memory = blue, compute = green, etc.)
- **Edge thickness**: Interaction frequency
- **Edge style**: Solid (healthy), dashed (degraded), dotted (failing)

## 📈 Interaction Flow Analysis

### **Communication Patterns**

```python
async def analyze_interactions():
    """Analyze component interaction patterns"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "http://localhost:8000/api/synergy/interactions"
        )
        
        interactions = response.json()['interactions']
        
        for interaction in interactions:
            print(f"{interaction['source']} → {interaction['target']}:")
            print(f"  Frequency: {interaction['frequency_per_day']}/day")
            print(f"  Latency: {interaction['avg_latency_ms']:.2f}ms")
            print(f"  Success rate: {interaction['success_rate']:.2%}")

await analyze_interactions()
```

### **Interaction Metrics**

- **Frequency**: Interactions per day
- **Latency**: Average response time (ms)
- **Success rate**: Successful calls / total calls
- **Data volume**: Bytes transferred

## 🎯 Synergy Score Metrics

### **Component Pair Analysis**

```python
async def get_synergy_scores():
    """Get synergy scores for component pairs"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            "http://localhost:8000/api/synergy/synergy-scores"
        )
        
        scores = response.json()['scores']
        
        for score in scores:
            print(f"{score['component_a']} ↔ {score['component_b']}:")
            print(f"  Synergy score: {score['score']:.2f}")
            print(f"  Integration: {score['integration_level']}")
            print(f"  Trend: {score['trend']}")
            print(f"  Opportunities: {score['optimization_opportunities']}")

await get_synergy_scores()
```

### **Integration Levels**

- **Full Integration** (score > 0.8): Seamless interaction, optimal performance
- **Partial Integration** (score 0.5-0.8): Good interaction, room for improvement
- **No Integration** (score < 0.5): Minimal interaction, significant optimization potential

### **Optimization Opportunities**

```python
# Example optimization recommendations
{
  "component_a": "symbolic_engine",
  "component_b": "aumemmanager",
  "score": 0.72,
  "optimization_opportunities": [
    "Reduce API call latency by caching",
    "Increase interaction frequency for better performance",
    "Add connection pooling"
  ]
}
```

## 🔄 Real-Time Updates

### **WebSocket Connection**

```javascript
// Connect to WebSocket for live updates
const ws = new WebSocket('ws://localhost:8000/ws/synergy');

ws.onopen = () => {
    console.log('Connected to Synergy Dashboard WebSocket');
};

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    
    if (data.type === 'component_update') {
        updateComponentStatus(data.component);
    } else if (data.type === 'interaction_update') {
        updateInteractionFlow(data.interaction);
    }
};

ws.onerror = (error) => {
    console.error('WebSocket error:', error);
};
```

### **Auto-Refresh**

Dashboard automatically refreshes every 5 seconds:
- Component health scores
- Resource usage metrics
- Interaction frequencies
- Synergy scores

## 🎨 User Interface Features

### **Filtering & Search**

```javascript
// Filter components by status
const activeComponents = components.filter(c => c.status === 'active');

// Search by name
const searchResults = components.filter(c => 
    c.name.toLowerCase().includes(searchTerm.toLowerCase())
);

// Filter by category
const memoryComponents = components.filter(c => c.category === 'memory');
```

### **Drill-Down Views**

Click any component to view:
- Detailed health metrics
- Historical performance charts
- Connected components
- Recent interactions
- Error logs

### **Responsive Design**

- Desktop: Full-width layout with sidebar
- Tablet: Stacked layout with collapsible sidebar
- Mobile: Single-column layout with tabs

## 📚 Related Pages

- [[Real-Time-Metrics]] - Metrics collection and aggregation
- [[Visualization-Components]] - Chart and graph components
- [[Dashboard-API]] - REST API reference

## 🎓 Next Steps

1. Review [[Real-Time-Metrics]] for metric details
2. Explore [[Visualization-Components]] for chart options
3. Check [[Dashboard-API]] for API integration
