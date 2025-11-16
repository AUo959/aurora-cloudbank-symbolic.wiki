# Real-Time Metrics

Real-time metrics collection, aggregation, and streaming for Aurora CloudBank Symbolic's Synergy Dashboard.

## 🌟 Overview

Real-Time Metrics provides:
- **Live data collection**: Health scores, resource usage, interaction metrics
- **Time-series aggregation**: Historical data with efficient storage
- **WebSocket streaming**: Push-based updates to dashboard
- **Metric calculations**: Derived metrics and trend analysis
- **DLP tracking**: All metrics tagged for audit trail

```
┌──────────────────────────────────────────────────────────┐
│           Real-Time Metrics Architecture                  │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌────────────────────────────────────────────────┐     │
│  │         Metric Collection                      │     │
│  │  ┌──────────────────────────────────────┐     │     │
│  │  │  Health Metrics                      │     │     │
│  │  │  - Component status (active/degraded)│     │     │
│  │  │  - Health scores (0-100%)            │     │     │
│  │  │  - Last heartbeat timestamps         │     │     │
│  │  └──────────────────────────────────────┘     │     │
│  │  ┌──────────────────────────────────────┐     │     │
│  │  │  Resource Metrics                    │     │     │
│  │  │  - CPU usage (%)                     │     │     │
│  │  │  - Memory usage (MB)                 │     │     │
│  │  │  - Network I/O (bytes/sec)           │     │     │
│  │  └──────────────────────────────────────┘     │     │
│  │  ┌──────────────────────────────────────┐     │     │
│  │  │  Interaction Metrics                 │     │     │
│  │  │  - Frequency (calls/day)             │     │     │
│  │  │  - Latency (ms)                      │     │     │
│  │  │  - Success rate (%)                  │     │     │
│  │  └──────────────────────────────────────┘     │     │
│  └────────────────────────────────────────────────┘     │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │       Time-Series Storage                      │     │
│  │  ┌────────────────────────────────────────┐   │     │
│  │  │  In-Memory Ring Buffer (5 min)        │   │     │
│  │  │  └→ Recent data for instant queries   │   │     │
│  │  └────────────────────────────────────────┘   │     │
│  │  ┌────────────────────────────────────────┐   │     │
│  │  │  Redis Cache (1 hour)                 │   │     │
│  │  │  └→ Medium-term aggregated data       │   │     │
│  │  └────────────────────────────────────────┘   │     │
│  │  ┌────────────────────────────────────────┐   │     │
│  │  │  Database (30 days)                   │   │     │
│  │  │  └→ Long-term historical data         │   │     │
│  │  └────────────────────────────────────────┘   │     │
│  └──────────────────────────────────────────────────┘   │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │         Metric Processing                      │     │
│  │  - Aggregation (min/max/avg/p95)              │     │
│  │  - Trend calculation (increasing/stable/down)  │     │
│  │  - Anomaly detection (z-score, thresholds)    │     │
│  │  - DLP tagging (context_tag addition)         │     │
│  └──────────────────────────────────────────────────┘   │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │        WebSocket Streaming                     │     │
│  │  - Push updates to connected clients          │     │
│  │  - Throttling (max 1 update/sec per client)   │     │
│  │  - Compression (gzip for large payloads)      │     │
│  └──────────────────────────────────────────────────┘   │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

## 📊 Metric Categories

### **Health Metrics**

```python
health_metrics = {
    'component_id': 'aumemmanager',
    'status': 'active',  # active, degraded, offline
    'health_score': 95.2,  # 0-100%
    'uptime_hours': 168.5,
    'last_heartbeat': '2025-06-15T10:30:00Z',
    'error_count_24h': 2,
    'warning_count_24h': 5
}
```

### **Resource Metrics**

```python
resource_metrics = {
    'component_id': 'quantum_simulator',
    'cpu_percent': 34.5,
    'memory_mb': 487.2,
    'memory_percent': 6.1,
    'disk_read_mb': 125.3,
    'disk_write_mb': 87.9,
    'network_rx_mbps': 12.5,
    'network_tx_mbps': 8.3
}
```

### **Interaction Metrics**

```python
interaction_metrics = {
    'source': 'symbolic_engine',
    'target': 'aumemmanager',
    'frequency_per_day': 1440,
    'avg_latency_ms': 12.5,
    'p95_latency_ms': 25.8,
    'p99_latency_ms': 45.3,
    'success_rate': 0.987,
    'error_rate': 0.013,
    'data_volume_mb': 342.7
}
```

## 🚀 Collection API

### **Record Component Health**

```python
import httpx
from datetime import datetime

async def record_health_metric(component_id: str, health_score: float):
    """Record component health metric"""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/api/synergy/metrics/health",
            json={
                'component_id': component_id,
                'health_score': health_score,
                'status': 'active' if health_score > 80 else 'degraded',
                'timestamp': datetime.utcnow().isoformat(),
                'context_tag': f'health_record_{component_id}'
            }
        )
        
        return response.json()

# Record health for multiple components
await record_health_metric('aumemmanager', 95.2)
await record_health_metric('quantum_simulator', 88.7)
```

### **Record Resource Usage**

```python
import psutil

async def record_resource_usage(component_id: str):
    """Record CPU and memory usage for component"""
    # Get actual system metrics
    cpu_percent = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/api/synergy/metrics/resources",
            json={
                'component_id': component_id,
                'cpu_percent': cpu_percent,
                'memory_mb': memory.used / (1024 ** 2),
                'memory_percent': memory.percent,
                'timestamp': datetime.utcnow().isoformat(),
                'context_tag': f'resource_record_{component_id}'
            }
        )
        
        return response.json()

await record_resource_usage('data_guardian')
```

### **Record Interaction**

```python
async def record_interaction(source: str, target: str, latency_ms: float, success: bool):
    """Record component interaction"""
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/api/synergy/metrics/interactions",
            json={
                'source': source,
                'target': target,
                'latency_ms': latency_ms,
                'success': success,
                'timestamp': datetime.utcnow().isoformat(),
                'context_tag': f'interaction_{source}_{target}'
            }
        )
        
        return response.json()

await record_interaction('symbolic_engine', 'aumemmanager', 12.5, True)
```

## 📈 Aggregation & Queries

### **Get Aggregated Metrics**

```python
async def get_aggregated_metrics(component_id: str, time_window: str = '1h'):
    """Get aggregated metrics for component
    
    time_window: '5m', '15m', '1h', '6h', '24h', '7d', '30d'
    """
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"http://localhost:8000/api/synergy/metrics/{component_id}",
            params={'time_window': time_window, 'aggregation': 'avg'}
        )
        
        metrics = response.json()
        
        print(f"{component_id} Metrics ({time_window}):")
        print(f"  Avg Health: {metrics['health_score']['avg']:.1f}%")
        print(f"  Min Health: {metrics['health_score']['min']:.1f}%")
        print(f"  Max Health: {metrics['health_score']['max']:.1f}%")
        print(f"  Avg CPU: {metrics['cpu_percent']['avg']:.1f}%")
        print(f"  Avg Memory: {metrics['memory_mb']['avg']:.1f} MB")
        
        return metrics

metrics = await get_aggregated_metrics('aumemmanager', '24h')
```

### **Calculate Trends**

```python
async def calculate_metric_trend(component_id: str, metric_name: str):
    """Calculate trend for specific metric"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"http://localhost:8000/api/synergy/metrics/{component_id}/trend",
            params={'metric': metric_name, 'time_window': '7d'}
        )
        
        trend = response.json()
        
        print(f"{metric_name} Trend:")
        print(f"  Direction: {trend['direction']}")  # increasing, stable, decreasing
        print(f"  Slope: {trend['slope']:.4f}")
        print(f"  Confidence: {trend['confidence']:.2%}")
        print(f"  Change per day: {trend['change_per_day']:.2f}")
        
        return trend

trend = await calculate_metric_trend('quantum_simulator', 'cpu_percent')
```

## 🔄 WebSocket Streaming

### **Connect to Metrics Stream**

```javascript
// JavaScript client for real-time metrics
const metricsWs = new WebSocket('ws://localhost:8000/ws/synergy/metrics');

metricsWs.onopen = () => {
    console.log('Connected to metrics stream');
    
    // Subscribe to specific components
    metricsWs.send(JSON.stringify({
        action: 'subscribe',
        components: ['aumemmanager', 'quantum_simulator'],
        metrics: ['health_score', 'cpu_percent']
    }));
};

metricsWs.onmessage = (event) => {
    const update = JSON.parse(event.data);
    
    console.log(`Metric update: ${update.component_id}`);
    console.log(`  ${update.metric_name}: ${update.value}`);
    console.log(`  Timestamp: ${update.timestamp}`);
    
    // Update dashboard UI
    updateMetricDisplay(update);
};
```

### **Python WebSocket Client**

```python
import asyncio
import websockets
import json

async def stream_metrics():
    """Stream real-time metrics via WebSocket"""
    uri = "ws://localhost:8000/ws/synergy/metrics"
    
    async with websockets.connect(uri) as websocket:
        # Subscribe to metrics
        await websocket.send(json.dumps({
            'action': 'subscribe',
            'components': ['*'],  # All components
            'metrics': ['health_score', 'cpu_percent']
        }))
        
        # Receive updates
        while True:
            message = await websocket.recv()
            update = json.loads(message)
            
            print(f"{update['component_id']}: "
                  f"{update['metric_name']} = {update['value']}")

asyncio.run(stream_metrics())
```

## 🎯 Derived Metrics

### **Synergy Score Calculation**

```python
def calculate_synergy_score(component_a: str, component_b: str, 
                           interactions: list) -> float:
    """Calculate synergy score between two components
    
    Score based on:
    - Interaction frequency (40%)
    - Latency (30%)
    - Success rate (30%)
    """
    # Filter interactions between components
    relevant = [i for i in interactions 
                if (i['source'] == component_a and i['target'] == component_b) or
                   (i['source'] == component_b and i['target'] == component_a)]
    
    if not relevant:
        return 0.0
    
    # Normalize metrics (0-1 scale)
    freq_score = min(sum(i['frequency_per_day'] for i in relevant) / 1000, 1.0)
    latency_score = 1.0 - min(sum(i['avg_latency_ms'] for i in relevant) / 100, 1.0)
    success_score = sum(i['success_rate'] for i in relevant) / len(relevant)
    
    # Weighted average
    synergy_score = (
        0.40 * freq_score +
        0.30 * latency_score +
        0.30 * success_score
    )
    
    return synergy_score
```

### **Health Score Calculation**

```python
def calculate_component_health(component_id: str, metrics: dict) -> float:
    """Calculate overall health score for component
    
    Score based on:
    - Uptime (25%)
    - Error rate (25%)
    - Response time (25%)
    - Resource usage (25%)
    """
    # Uptime score
    uptime_score = min(metrics['uptime_hours'] / 168, 1.0)  # Max at 1 week
    
    # Error score (inverse)
    error_score = 1.0 - min(metrics['error_count_24h'] / 100, 1.0)
    
    # Response time score (inverse)
    response_score = 1.0 - min(metrics['avg_latency_ms'] / 1000, 1.0)
    
    # Resource score (inverse)
    resource_score = 1.0 - (
        0.5 * metrics['cpu_percent'] / 100 +
        0.5 * metrics['memory_percent'] / 100
    )
    
    # Weighted average (0-1 scale)
    health = (
        0.25 * uptime_score +
        0.25 * error_score +
        0.25 * response_score +
        0.25 * resource_score
    )
    
    # Convert to 0-100 scale
    return health * 100
```

## 🔍 Anomaly Detection

### **Statistical Anomaly Detection**

```python
async def detect_anomalies(component_id: str, metric_name: str):
    """Detect statistical anomalies using z-score"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"http://localhost:8000/api/synergy/metrics/{component_id}/anomalies",
            params={
                'metric': metric_name,
                'time_window': '24h',
                'z_threshold': 3.0
            }
        )
        
        anomalies = response.json()['anomalies']
        
        for anomaly in anomalies:
            print(f"Anomaly detected:")
            print(f"  Metric: {anomaly['metric_name']}")
            print(f"  Value: {anomaly['value']}")
            print(f"  Expected: {anomaly['baseline_mean']:.2f}")
            print(f"  Z-score: {anomaly['z_score']:.2f}")
            print(f"  Timestamp: {anomaly['timestamp']}")
        
        return anomalies

anomalies = await detect_anomalies('quantum_simulator', 'cpu_percent')
```

## 📚 Related Pages

- [[Dashboard-Overview]] - Dashboard introduction
- [[Visualization-Components]] - Chart components
- [[Dashboard-API]] - REST API reference

## 🎓 Next Steps

1. Review [[Visualization-Components]] for charts
2. Explore [[Dashboard-API]] for API details
3. Check [[Dashboard-Overview]] for navigation
