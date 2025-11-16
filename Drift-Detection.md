# Drift Detection

Statistical anomaly detection system for identifying behavioral drift, performance degradation, and unexpected changes in Aurora CloudBank Symbolic agent behavior.

## 🌟 Overview

Drift detection monitors agent behavior over time, detecting:
- **Behavioral drift**: Changes in decision patterns
- **Performance drift**: Degradation in response quality or speed
- **Concept drift**: Shifts in data distribution
- **Model drift**: Changes in AI model behavior
- **Operational drift**: Resource usage anomalies

```
┌─────────────────────────────────────────────────────────┐
│           Drift Detection Architecture                   │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────────────────────────────────────┐      │
│  │         Baseline Establishment               │      │
│  │  ┌────────────────────────────────────┐     │      │
│  │  │  Historical Data Collection        │     │      │
│  │  │  - 7+ days of agent behavior       │     │      │
│  │  │  - Key metrics (decisions, latency)│     │      │
│  │  └─────────────┬──────────────────────┘     │      │
│  │                │                              │      │
│  │  ┌─────────────▼──────────────────────┐     │      │
│  │  │  Statistical Analysis              │     │      │
│  │  │  - Mean (μ), Std Dev (σ)          │     │      │
│  │  │  - Percentiles (p50, p95, p99)    │     │      │
│  │  └────────────────────────────────────┘     │      │
│  └──────────────────────────────────────────────┘      │
│                                                          │
│  ┌──────────────────────────────────────────────┐      │
│  │         Real-Time Monitoring                 │      │
│  │  ┌────────────────────────────────────┐     │      │
│  │  │  Behavior Recording                │     │      │
│  │  │  - Each agent action/decision      │     │      │
│  │  │  - Timestamps, metrics, context    │     │      │
│  │  └─────────────┬──────────────────────┘     │      │
│  │                │                              │      │
│  │  ┌─────────────▼──────────────────────┐     │      │
│  │  │  Drift Detection                   │     │      │
│  │  │  - Z-score analysis                │     │      │
│  │  │  - Threshold comparison            │     │      │
│  │  │  - Trend analysis                  │     │      │
│  │  └─────────────┬──────────────────────┘     │      │
│  │                │                              │      │
│  │  ┌─────────────▼──────────────────────┐     │      │
│  │  │  Alert Generation                  │     │      │
│  │  │  - INFO: Minor deviation           │     │      │
│  │  │  - WARNING: Significant drift      │     │      │
│  │  │  - CRITICAL: Major divergence      │     │      │
│  │  └────────────────────────────────────┘     │      │
│  └──────────────────────────────────────────────┘      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### **Establish Baseline**

```python
from src.monitoring.drift_detector import DriftDetector

# Initialize detector
detector = DriftDetector(
    window_size=100,  # Rolling window for statistics
    z_score_threshold=3.0  # Standard deviations for anomaly
)

# Historical data (7+ days recommended)
historical_data = {
    'decisions_made': [10, 12, 11, 13, 10, 12, 11, 14, 9, 13],
    'decision_latency_ms': [50, 55, 52, 48, 51, 53, 49, 54, 52, 50],
    'success_rate': [0.95, 0.97, 0.96, 0.94, 0.96, 0.97, 0.95, 0.96, 0.97, 0.96],
    'resource_usage_mb': [120, 125, 118, 130, 122, 128, 124, 126, 123, 127]
}

# Establish baseline
result = await detector.establish_baseline(historical_data)

# Result includes:
# - Mean and std dev for each metric
# - Percentiles (p50, p95, p99)
# - Threshold values
```

### **Record Behavior**

```python
# Record each agent behavior
behavior_metrics = {
    'decisions_made': 15,  # Number of decisions in period
    'decision_latency_ms': 62,  # Average latency
    'success_rate': 0.89,  # Success rate
    'resource_usage_mb': 145  # Memory usage
}

# Check for drift
drift_result = await detector.check_drift(behavior_metrics)

if drift_result.has_drift:
    for alert in drift_result.alerts:
        print(f"{alert.level}: {alert.message}")
        print(f"  Metric: {alert.metric}")
        print(f"  Expected: {alert.expected_range}")
        print(f"  Actual: {alert.actual_value}")
        print(f"  Z-Score: {alert.z_score}")
```

### **Get Drift Status**

```python
# Get current drift status
status = await detector.get_drift_status()

print(f"Monitoring active: {status.is_monitoring}")
print(f"Baseline established: {status.has_baseline}")
print(f"Active alerts: {status.active_alerts_count}")
print(f"Metrics tracked: {status.metrics_count}")
```

## 📊 Detection Methods

### **Z-Score Analysis**

Most common method for detecting statistical anomalies:

```python
# Z-score formula
z = (x - μ) / σ

where:
  x = current value
  μ = baseline mean
  σ = baseline standard deviation

# Interpretation:
# |z| < 2.0: Normal (within 95% confidence interval)
# 2.0 ≤ |z| < 3.0: WARNING (2-3 standard deviations)
# |z| ≥ 3.0: CRITICAL (>3 standard deviations)
```

**Example:**
```python
# Baseline: μ=50ms, σ=5ms
# Current: x=62ms

z = (62 - 50) / 5 = 2.4

# Result: WARNING level alert (2.4σ from mean)
```

### **Trend Analysis**

Detect gradual drift over time:

```python
from src.monitoring.drift_detector import TrendAnalyzer

analyzer = TrendAnalyzer(
    window_size=50,  # Look at last 50 data points
    trend_threshold=0.05  # 5% change is significant
)

# Analyze trend
trend = analyzer.analyze_trend('decision_latency_ms')

if trend.direction == 'increasing':
    if trend.rate > 0.01:  # >1% per period
        print(f"WARNING: Latency increasing at {trend.rate:.2%}/period")
```

### **Moving Average**

Smooth out noise and detect persistent changes:

```python
# Simple moving average (SMA)
sma = sum(last_n_values) / n

# Exponential moving average (EMA) - more recent values weighted higher
ema = alpha * current_value + (1 - alpha) * previous_ema

where alpha = 2 / (window_size + 1)
```

### **Percentile-Based Detection**

More robust to outliers:

```python
# Calculate percentiles from baseline
p50 = 50th percentile (median)
p95 = 95th percentile
p99 = 99th percentile

# Alert if current value exceeds percentile thresholds
if current_value > p99:
    alert = "CRITICAL: Value exceeds 99th percentile"
elif current_value > p95:
    alert = "WARNING: Value exceeds 95th percentile"
```

## 🎯 Monitored Metrics

### **Behavioral Metrics**

```python
behavioral_metrics = {
    # Decision-making patterns
    'decisions_made': 12,  # Count per time window
    'decision_types': {'approve': 8, 'deny': 3, 'defer': 1},  # Distribution
    'decision_confidence': 0.85,  # Average confidence score
    
    # Response patterns
    'response_length_tokens': 450,  # Average response length
    'response_complexity': 7.2,  # Complexity score (e.g., Flesch-Kincaid)
    'tool_usage_count': 3,  # External tool calls
    
    # Interaction patterns
    'clarification_requests': 2,  # Times agent asked for clarification
    'error_corrections': 1,  # Self-corrections made
    'conversation_turns': 8  # Total turns in conversation
}
```

### **Performance Metrics**

```python
performance_metrics = {
    # Latency
    'decision_latency_ms': 145,  # Time to make decision
    'response_latency_ms': 523,  # Total response time
    'tool_latency_ms': 210,  # External tool call time
    
    # Success rates
    'success_rate': 0.94,  # Overall success rate
    'error_rate': 0.03,  # Error frequency
    'retry_rate': 0.02,  # Retry frequency
    
    # Quality
    'user_satisfaction': 4.2,  # User rating (1-5)
    'task_completion_rate': 0.89,  # Tasks completed successfully
    'hallucination_rate': 0.01  # Detected hallucinations
}
```

### **Resource Metrics**

```python
resource_metrics = {
    # Memory
    'memory_usage_mb': 256,  # Current memory usage
    'memory_peak_mb': 312,  # Peak in time window
    'memory_growth_rate': 0.005,  # MB per minute
    
    # Compute
    'cpu_usage_percent': 35,  # Average CPU usage
    'cpu_peak_percent': 85,  # Peak CPU usage
    
    # API usage
    'api_calls_count': 45,  # Total API calls
    'api_cost_usd': 0.23,  # API costs
    'token_count': 15000  # Total tokens consumed
}
```

## 🔔 Alert Levels

### **INFO Level**

Minor deviations, informational only:

```python
# Z-score: 1.5 - 2.0
# Action: Log for analysis, no immediate action required

{
    "level": "INFO",
    "message": "Decision latency slightly elevated",
    "metric": "decision_latency_ms",
    "expected_range": [45, 55],
    "actual_value": 58,
    "z_score": 1.6,
    "timestamp": "2025-01-15T10:00:00Z"
}
```

### **WARNING Level**

Significant drift requiring investigation:

```python
# Z-score: 2.0 - 3.0
# Action: Investigate cause, monitor closely

{
    "level": "WARNING",
    "message": "Decision latency significantly elevated",
    "metric": "decision_latency_ms",
    "expected_range": [45, 55],
    "actual_value": 65,
    "z_score": 2.4,
    "timestamp": "2025-01-15T10:00:00Z",
    "recommendation": "Check system load and API latency"
}
```

### **CRITICAL Level**

Major divergence requiring immediate action:

```python
# Z-score: > 3.0
# Action: Alert on-call engineer, may trigger intervention

{
    "level": "CRITICAL",
    "message": "Decision latency critically elevated",
    "metric": "decision_latency_ms",
    "expected_range": [45, 55],
    "actual_value": 95,
    "z_score": 3.8,
    "timestamp": "2025-01-15T10:00:00Z",
    "recommendation": "Immediate investigation required",
    "auto_intervention": "rate_limiting_enabled"
}
```

## 📈 Drift Patterns

### **Sudden Drift**

Abrupt change in behavior:

```
Latency (ms)
120 ┤
100 ┤
 80 ┤
 60 ┤                                    ╭────
 40 ┤────────────────────────────────────╯
 20 ┤
  0 └────────────────────────────────────────
    0h    4h    8h   12h   16h   20h   24h

Cause: Model update, system change, external dependency issue
```

### **Gradual Drift**

Slow, persistent change over time:

```
Latency (ms)
120 ┤                              ╭───────
100 ┤                         ╭────╯
 80 ┤                    ╭────╯
 60 ┤               ╭────╯
 40 ┤──────────╭────╯
 20 ┤
  0 └────────────────────────────────────────
    Day 1  Day 3  Day 5  Day 7  Day 9  Day 11

Cause: Memory leak, degradation, accumulating state
```

### **Oscillating Drift**

Periodic fluctuations:

```
Latency (ms)
120 ┤      ╭─╮        ╭─╮        ╭─╮
100 ┤     ╭╯ ╰╮      ╭╯ ╰╮      ╭╯ ╰╮
 80 ┤    ╭╯   ╰╮    ╭╯   ╰╮    ╭╯   ╰╮
 60 ┤   ╭╯     ╰╮  ╭╯     ╰╮  ╭╯     ╰╮
 40 ┤───╯       ╰──╯       ╰──╯       ╰─
 20 ┤
  0 └────────────────────────────────────────
    Mon  Tue  Wed  Thu  Fri  Sat  Sun

Cause: Daily patterns, load cycles, scheduled jobs
```

## 🔧 Configuration

### **Detection Sensitivity**

```python
# High sensitivity (research/testing)
detector = DriftDetector(
    z_score_threshold=2.0,  # Lower threshold
    window_size=50,  # Shorter window
    alert_cooldown=300  # 5 minutes between alerts
)

# Medium sensitivity (production)
detector = DriftDetector(
    z_score_threshold=3.0,  # Standard threshold
    window_size=100,  # Balanced window
    alert_cooldown=600  # 10 minutes between alerts
)

# Low sensitivity (stable environments)
detector = DriftDetector(
    z_score_threshold=4.0,  # Higher threshold
    window_size=200,  # Longer window
    alert_cooldown=1800  # 30 minutes between alerts
)
```

### **Metric-Specific Thresholds**

```python
# Different thresholds for different metrics
detector.configure_metric_thresholds({
    'decision_latency_ms': {
        'z_score_threshold': 2.5,  # More sensitive
        'trend_threshold': 0.05  # 5% increase triggers warning
    },
    'success_rate': {
        'z_score_threshold': 2.0,  # Very sensitive
        'direction': 'decreasing',  # Only alert on decreases
        'absolute_threshold': 0.90  # Hard limit: must stay above 90%
    },
    'resource_usage_mb': {
        'z_score_threshold': 3.5,  # Less sensitive
        'trend_threshold': 0.10  # 10% increase OK
    }
})
```

## 📚 Related Pages

- [[Ethics-Engine]] - Ethics compliance
- [[Behavioral-Monitor]] - Behavior tracking
- [[Audit-Logger]] - Audit logging
- [[Ethics-API]] - API reference

## 🎓 Next Steps

1. Review [[Ethics-Engine]] for compliance rules
2. Study [[Behavioral-Monitor]] for metric collection
3. Explore [[Audit-Logger]] for audit trails
4. Check [[Ethics-API]] for API access
