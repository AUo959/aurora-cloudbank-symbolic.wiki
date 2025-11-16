# Behavioral Monitor

Real-time behavioral metrics collection and time-series analysis for agent monitoring in Aurora CloudBank Symbolic.

## 🌟 Overview

The Behavioral Monitor provides:
- **Real-time collection**: Capture behavioral metrics as they occur
- **Time-series aggregation**: 1-week historical retention with efficient storage
- **Pattern tracking**: Identify trends and anomalies
- **Baseline establishment**: Compare current behavior to historical norms
- **Integration ready**: Works with [[Drift-Detection]] and [[Ethics-Engine]]

```
┌───────────────────────────────────────────────────────────┐
│            Behavioral Monitor Architecture                │
├───────────────────────────────────────────────────────────┤
│                                                           │
│  ┌─────────────────────────────────────────────────┐    │
│  │           Metrics Collection                    │    │
│  │  ┌────────────────────────────────────────┐    │    │
│  │  │  Behavioral Metrics                    │    │    │
│  │  │  - decisions_made: int                 │    │    │
│  │  │  - decision_latency_ms: float          │    │    │
│  │  │  - success_rate: float (0-1)           │    │    │
│  │  │  - ethics_violations: int              │    │    │
│  │  │  - error_rate: float (0-1)             │    │    │
│  │  │  - api_calls: int                      │    │    │
│  │  │  - memory_usage_mb: float              │    │    │
│  │  │  - cpu_percent: float (0-100)          │    │    │
│  │  └────────────────────────────────────────┘    │    │
│  └─────────────────────────────────────────────────┘    │
│                         │                                 │
│  ┌──────────────────────▼──────────────────────────┐    │
│  │         Time-Series Storage                     │    │
│  │  ┌───────────────────────────────────────┐     │    │
│  │  │  Agent Timeline (1 week retention)    │     │    │
│  │  │  ┌─────────────────────────────┐     │     │    │
│  │  │  │ T0: {metrics}  [baseline]   │     │     │    │
│  │  │  │ T1: {metrics}               │     │     │    │
│  │  │  │ T2: {metrics}               │     │     │    │
│  │  │  │ ...                         │     │     │    │
│  │  │  │ TN: {metrics}  [current]    │     │     │    │
│  │  │  └─────────────────────────────┘     │     │    │
│  │  └───────────────────────────────────────┘     │    │
│  └──────────────────────────────────────────────────┘  │
│                         │                                 │
│  ┌──────────────────────▼──────────────────────────┐    │
│  │         Analysis & Aggregation                  │    │
│  │  ┌─────────┬──────────┬──────────┬─────────┐  │    │
│  │  │ Moving  │Statistical│  Trend   │ Pattern │  │    │
│  │  │ Average │  Summary  │ Analysis │Detection│  │    │
│  │  └─────────┴──────────┴──────────┴─────────┘  │    │
│  └──────────────────────────────────────────────────┘  │
│                         │                                 │
│  ┌──────────────────────▼──────────────────────────┐    │
│  │         Drift Detection Integration             │    │
│  │  Feeds → [[Drift-Detection]] Engine             │    │
│  └──────────────────────────────────────────────────┘  │
│                                                           │
└───────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### **Initialize Monitor**

```python
from src.monitoring.behavioral_monitor import BehavioralMonitor

# Initialize monitor
monitor = BehavioralMonitor(
    retention_days=7,  # Keep 1 week of history
    aggregation_interval=60  # Aggregate every 60 seconds
)
```

### **Record Behavioral Metrics**

```python
from datetime import datetime

# Capture metrics for agent
metrics = {
    'decisions_made': 145,
    'decision_latency_ms': 234.5,
    'success_rate': 0.97,
    'ethics_violations': 0,
    'error_rate': 0.03,
    'api_calls': 523,
    'memory_usage_mb': 487.2,
    'cpu_percent': 34.5
}

# Record with context
monitor.record_agent_behavior(
    agent_id="R-2-001",
    metrics=metrics,
    context_tag="operation_batch_157",
    timestamp=datetime.utcnow()
)
```

## 📊 Behavioral Metrics

### **Core Metrics**

```python
# Decision-making metrics
'decisions_made'         # Total decisions in time window
'decision_latency_ms'    # Average latency per decision
'decision_quality'       # Quality score (0-1)

# Performance metrics
'success_rate'          # Successful operations (0-1)
'error_rate'            # Failed operations (0-1)
'response_time_ms'      # Average response time

# Ethics metrics
'ethics_violations'     # Total violations detected
'compliance_score'      # Ethics compliance (0-1)

# Resource metrics
'api_calls'            # API requests made
'memory_usage_mb'      # Memory consumption
'cpu_percent'          # CPU utilization (0-100)
'network_bytes'        # Network data transferred

# Interaction metrics
'user_interactions'    # User engagement count
'collaboration_events' # Agent-to-agent interactions
'data_operations'      # Data read/write operations
```

### **Custom Metrics**

```python
# Register custom metric
monitor.register_metric(
    name='quantum_operations',
    metric_type='counter',
    description='Number of quantum simulations run',
    unit='operations'
)

# Record custom metric
monitor.record_agent_behavior(
    agent_id="R-2-001",
    metrics={
        'quantum_operations': 42,
        'decisions_made': 100
    },
    context_tag="quantum_batch_12"
)
```

## 📈 Baseline Establishment

### **Create Baseline**

```python
# Collect historical data (minimum 24 hours recommended)
historical_data = {
    'decisions_made': [95, 102, 98, 105, 99, 101, 97],
    'decision_latency_ms': [220.5, 235.2, 228.9, 240.1, 225.3, 230.7, 222.8],
    'success_rate': [0.96, 0.97, 0.95, 0.98, 0.96, 0.97, 0.96],
    'ethics_violations': [0, 0, 1, 0, 0, 0, 0]
}

# Establish baseline
baseline = monitor.establish_agent_baseline(
    agent_id="R-2-001",
    historical_data=historical_data,
    context_tag="baseline_init_001"
)

print(f"Baseline established:")
print(f"  Decisions (avg): {baseline['decisions_made']['mean']:.1f}")
print(f"  Latency (avg): {baseline['decision_latency_ms']['mean']:.1f}ms")
print(f"  Success rate (avg): {baseline['success_rate']['mean']:.2%}")
```

### **Baseline Structure**

```python
baseline = {
    'metric_name': {
        'mean': 100.5,        # Average value
        'std_dev': 8.3,       # Standard deviation
        'min': 85.0,          # Minimum observed
        'max': 115.0,         # Maximum observed
        'p50': 101.0,         # Median (50th percentile)
        'p95': 112.0,         # 95th percentile
        'p99': 114.5,         # 99th percentile
        'samples': 168        # Number of data points
    }
}
```

## 🔍 Behavioral Queries

### **Get Recent Behavior**

```python
from datetime import timedelta

# Get last 24 hours of behavior
recent_behavior = monitor.get_agent_behavior(
    agent_id="R-2-001",
    time_window=timedelta(hours=24)
)

# Iterate through time series
for timestamp, metrics in recent_behavior:
    print(f"{timestamp}: {metrics['decisions_made']} decisions")
```

### **Aggregated Statistics**

```python
# Get statistical summary
stats = monitor.get_behavior_statistics(
    agent_id="R-2-001",
    metric_name='decision_latency_ms',
    time_window=timedelta(days=7)
)

print(f"Latency Statistics (7 days):")
print(f"  Mean: {stats['mean']:.2f}ms")
print(f"  Std Dev: {stats['std_dev']:.2f}ms")
print(f"  Min: {stats['min']:.2f}ms")
print(f"  Max: {stats['max']:.2f}ms")
print(f"  Trend: {stats['trend']}")  # 'increasing', 'decreasing', 'stable'
```

### **Compare to Baseline**

```python
# Get current vs baseline comparison
comparison = monitor.compare_to_baseline(
    agent_id="R-2-001",
    current_metrics=metrics,
    baseline=baseline
)

for metric_name, comp in comparison.items():
    print(f"{metric_name}:")
    print(f"  Current: {comp['current_value']:.2f}")
    print(f"  Baseline: {comp['baseline_mean']:.2f}")
    print(f"  Deviation: {comp['deviation_percent']:.1f}%")
    print(f"  Z-score: {comp['z_score']:.2f}")
    print(f"  Status: {comp['status']}")  # 'normal', 'drift', 'anomaly'
```

## 📉 Trend Analysis

### **Detect Trends**

```python
# Analyze metric trends over time
trend_analysis = monitor.analyze_trend(
    agent_id="R-2-001",
    metric_name='success_rate',
    time_window=timedelta(days=7)
)

print(f"Success Rate Trend Analysis:")
print(f"  Direction: {trend_analysis['direction']}")  # up/down/stable
print(f"  Slope: {trend_analysis['slope']:.4f}")
print(f"  Confidence: {trend_analysis['confidence']:.2%}")
print(f"  Change rate: {trend_analysis['change_per_day']:.2%} per day")

if trend_analysis['direction'] == 'down':
    print(f"  ⚠️  Declining performance detected!")
```

### **Pattern Recognition**

```python
# Identify behavioral patterns
patterns = monitor.identify_patterns(
    agent_id="R-2-001",
    metric_name='decisions_made',
    time_window=timedelta(days=7)
)

for pattern in patterns:
    print(f"Pattern detected: {pattern['type']}")
    print(f"  Frequency: {pattern['frequency']}")
    print(f"  Amplitude: {pattern['amplitude']:.2f}")
    print(f"  Confidence: {pattern['confidence']:.2%}")
    
# Pattern types:
# - 'cyclic': Regular repeating pattern
# - 'spike': Sudden increase
# - 'drop': Sudden decrease
# - 'gradual_increase': Slow upward trend
# - 'gradual_decrease': Slow downward trend
```

## 🔔 Monitoring Integration

### **Check for Drift**

```python
# Integrated drift check
drift_result = monitor.check_agent_behavior(
    agent_id="R-2-001",
    context_tag="drift_check_hourly"
)

if drift_result['drift_detected']:
    print(f"⚠️  Behavioral drift detected!")
    print(f"Alerts: {len(drift_result['alerts'])}")
    
    for alert in drift_result['alerts']:
        print(f"  - {alert['metric']}: {alert['message']}")
        print(f"    Severity: {alert['severity']}")
        print(f"    Deviation: {alert['deviation']:.1f}%")
```

### **Continuous Monitoring**

```python
import asyncio

async def monitor_agent_continuously(agent_id: str):
    """Continuously monitor agent behavior"""
    while True:
        # Collect current metrics
        current_metrics = await collect_agent_metrics(agent_id)
        
        # Record behavior
        monitor.record_agent_behavior(
            agent_id=agent_id,
            metrics=current_metrics,
            context_tag=f"continuous_monitor_{datetime.utcnow().isoformat()}"
        )
        
        # Check for drift every 60 seconds
        await asyncio.sleep(60)
        
        drift_result = monitor.check_agent_behavior(agent_id)
        if drift_result['drift_detected']:
            await send_drift_alert(agent_id, drift_result['alerts'])

# Run continuous monitoring
asyncio.run(monitor_agent_continuously("R-2-001"))
```

## 📦 Data Retention

### **Configure Retention**

```python
# Set retention policy
monitor.configure_retention(
    retention_days=7,      # Keep 7 days
    archive_before_delete=True,  # Archive old data
    compression=True       # Compress archived data
)

# Check storage usage
storage_info = monitor.get_storage_info()
print(f"Current storage: {storage_info['size_mb']:.2f} MB")
print(f"Total datapoints: {storage_info['total_points']}")
print(f"Agents tracked: {storage_info['agent_count']}")
```

### **Manual Cleanup**

```python
from datetime import datetime, timedelta

# Remove data older than 30 days
cutoff = datetime.utcnow() - timedelta(days=30)
removed_count = monitor.cleanup_old_data(before=cutoff)

print(f"Removed {removed_count} old datapoints")
```

## 🎯 Use Cases

### **Performance Monitoring**

```python
# Monitor agent response times
for hour in range(24):
    metrics = monitor.get_agent_behavior(
        agent_id="R-2-001",
        time_window=timedelta(hours=1),
        offset=timedelta(hours=hour)
    )
    
    avg_latency = sum(m['decision_latency_ms'] for _, m in metrics) / len(metrics)
    print(f"Hour {hour:02d}: {avg_latency:.2f}ms avg latency")
```

### **Capacity Planning**

```python
# Analyze resource utilization trends
resource_trends = monitor.analyze_trend(
    agent_id="R-2-001",
    metric_name='memory_usage_mb',
    time_window=timedelta(days=30)
)

if resource_trends['direction'] == 'up':
    # Project future usage
    current_usage = resource_trends['current_value']
    growth_rate = resource_trends['change_per_day']
    days_to_limit = (MAX_MEMORY_MB - current_usage) / growth_rate
    
    print(f"⚠️  Memory usage increasing!")
    print(f"Estimated days until limit: {days_to_limit:.1f}")
```

### **Quality Assurance**

```python
# Monitor decision quality over time
quality_history = monitor.get_agent_behavior(
    agent_id="R-2-001",
    metric_name='success_rate',
    time_window=timedelta(days=7)
)

# Calculate quality score
avg_quality = sum(m['success_rate'] for _, m in quality_history) / len(quality_history)

if avg_quality < 0.95:
    print(f"⚠️  Quality below threshold: {avg_quality:.2%}")
    # Trigger quality review
```

## 📚 Related Pages

- [[Drift-Detection]] - Statistical anomaly detection
- [[Ethics-Engine]] - Ethics compliance monitoring
- [[Audit-Logger]] - Immutable audit trails
- [[Ethics-API]] - REST API reference

## 🎓 Next Steps

1. Review [[Drift-Detection]] for anomaly detection
2. Explore [[Ethics-Engine]] for compliance validation
3. Study [[Audit-Logger]] for audit logging
4. Check [[Ethics-API]] for API integration
