# Anomaly Detection

Automatic detection of performance degradation, behavioral drift, and system anomalies using statistical analysis, machine learning, and rule-based heuristics.

## 🌟 Overview

Aurora's anomaly detection system provides:
- **Performance anomaly detection**: Latency spikes, throughput drops
- **Behavioral drift detection**: Changes in system behavior patterns
- **Resource anomaly detection**: Memory leaks, CPU spikes
- **Security anomaly detection**: Unusual access patterns
- **Predictive alerting**: Proactive issue identification

```
┌─────────────────────────────────────────────────────────┐
│          Anomaly Detection Architecture                  │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────────────────────────────────────┐      │
│  │         Data Collection Layer                 │      │
│  │  ┌────────┐ ┌────────┐ ┌────────┐ ┌────────┐│      │
│  │  │Metrics │ │ Traces │ │  Logs  │ │Events  ││      │
│  │  └───┬────┘ └───┬────┘ └───┬────┘ └───┬────┘│      │
│  └──────┼──────────┼──────────┼──────────┼──────┘      │
│         │          │          │          │              │
│  ┌──────▼──────────▼──────────▼──────────▼──────┐      │
│  │      Time Series Database (Prometheus)        │      │
│  └──────┬──────────┬──────────┬──────────┬──────┘      │
│         │          │          │          │              │
│  ┌──────▼──────────▼──────────▼──────────▼──────┐      │
│  │         Anomaly Detection Engine              │      │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐        │      │
│  │  │Z-Score  │ │  IQR    │ │ Prophet │        │      │
│  │  │Detector │ │Detector │ │Forecaster│        │      │
│  │  └────┬────┘ └────┬────┘ └────┬────┘        │      │
│  └───────┼───────────┼───────────┼──────────────┘      │
│          │           │           │                       │
│  ┌───────▼───────────▼───────────▼──────────────┐      │
│  │          Alert Classification                 │      │
│  │   LOW │ MEDIUM │ HIGH │ CRITICAL              │      │
│  └───────┬───────────┬───────────┬──────────────┘      │
│          │           │           │                       │
│  ┌───────▼───────────▼───────────▼──────────────┐      │
│  │         Notification System                   │      │
│  │   Slack │ Email │ PagerDuty │ Webhook         │      │
│  └───────────────────────────────────────────────┘      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### **Enable Anomaly Detection**

```python
from src.monitoring.anomaly_detection import AnomalyDetector

# Initialize detector
detector = AnomalyDetector(
    metrics_source="prometheus",
    detection_methods=["zscore", "iqr", "prophet"],
    alert_threshold="MEDIUM"
)

# Start monitoring
await detector.start()
```

### **Monitor Specific Metric**

```python
# Monitor request latency
detector.monitor_metric(
    metric_name="http_request_duration_seconds",
    detection_method="zscore",
    sensitivity=2.5,  # Standard deviations
    window_size="5m",  # Rolling window
    labels={"endpoint": "/memory/create"}
)
```

### **Custom Anomaly Rules**

```python
# Define custom rule
detector.add_rule(
    name="high_error_rate",
    condition="rate(http_requests_total{status='5xx'}[5m]) > 0.05",
    severity="HIGH",
    message="Error rate exceeds 5%"
)
```

## 📊 Detection Methods

### **1. Z-Score Detection**

Statistical method detecting deviations from mean:

```python
from src.monitoring.anomaly_detection import ZScoreDetector

detector = ZScoreDetector(
    window_size="1h",    # Rolling window for stats
    threshold=3.0,       # Standard deviations
    min_samples=30       # Minimum data points
)

# Example: Detect latency anomalies
latencies = [0.1, 0.12, 0.11, 0.13, 0.95, 0.11]  # 0.95 is anomaly
anomalies = detector.detect(latencies)

# Returns: [4] (index of 0.95)
```

**Algorithm:**
```
z = (x - μ) / σ
where:
  x = current value
  μ = mean of window
  σ = standard deviation of window
  
Anomaly if: |z| > threshold
```

**Best For:**
- Normally distributed metrics
- Detecting sudden spikes/drops
- Simple, interpretable results

### **2. IQR (Interquartile Range) Detection**

Robust method using percentiles:

```python
from src.monitoring.anomaly_detection import IQRDetector

detector = IQRDetector(
    window_size="1h",
    multiplier=1.5  # IQR multiplier (1.5 = outlier, 3.0 = extreme)
)

# More robust to outliers than Z-Score
anomalies = detector.detect(data)
```

**Algorithm:**
```
Q1 = 25th percentile
Q3 = 75th percentile
IQR = Q3 - Q1

Lower bound = Q1 - (multiplier × IQR)
Upper bound = Q3 + (multiplier × IQR)

Anomaly if: x < lower_bound OR x > upper_bound
```

**Best For:**
- Non-normally distributed metrics
- Skewed distributions
- Robust to existing outliers

### **3. Prophet Forecasting**

Time series forecasting detecting deviations from predictions:

```python
from src.monitoring.anomaly_detection import ProphetDetector

detector = ProphetDetector(
    history_days=30,      # Training data
    forecast_periods=1,   # Predict next period
    interval_width=0.95   # Confidence interval (95%)
)

# Detects values outside confidence interval
anomalies = detector.detect_with_forecast(timeseries_data)
```

**Algorithm:**
```
forecast = trend + seasonality + holidays
confidence_interval = forecast ± (uncertainty × interval_width)

Anomaly if: x < lower_bound OR x > upper_bound
```

**Best For:**
- Time series with trends
- Seasonal patterns
- Predictive alerting

### **4. Isolation Forest**

Machine learning for multivariate anomalies:

```python
from src.monitoring.anomaly_detection import IsolationForestDetector

detector = IsolationForestDetector(
    n_estimators=100,
    contamination=0.01  # Expected anomaly rate
)

# Train on multiple metrics simultaneously
detector.fit([
    cpu_usage,
    memory_usage,
    request_rate,
    error_rate
])

# Detect complex anomalies
anomalies = detector.detect(current_metrics)
```

**Best For:**
- Complex, multivariate patterns
- Unknown anomaly types
- High-dimensional data

## 🎯 Anomaly Types

### **Performance Anomalies**

```python
# Latency spike detection
detector.monitor_metric(
    metric_name="http_request_duration_seconds",
    detection_method="zscore",
    threshold=3.0,
    alert_config={
        "severity": "HIGH",
        "message": "Request latency anomaly detected"
    }
)

# Throughput drop detection
detector.monitor_metric(
    metric_name="http_requests_total",
    detection_method="prophet",
    forecast_config={
        "history_days": 7,
        "interval_width": 0.90
    },
    alert_config={
        "severity": "MEDIUM",
        "message": "Request rate below forecast"
    }
)
```

### **Resource Anomalies**

```python
# Memory leak detection (steady increase)
detector.add_trend_rule(
    metric_name="process_resident_memory_bytes",
    trend_direction="increasing",
    min_duration="30m",
    min_increase_rate=0.01,  # 1% per minute
    alert_config={
        "severity": "CRITICAL",
        "message": "Potential memory leak detected"
    }
)

# CPU spike detection
detector.monitor_metric(
    metric_name="process_cpu_seconds_total",
    detection_method="iqr",
    multiplier=2.0,
    alert_config={
        "severity": "MEDIUM",
        "message": "CPU usage spike"
    }
)
```

### **Behavioral Drift**

```python
# API usage pattern change
detector.add_pattern_rule(
    metric_name="http_requests_total",
    pattern_type="distribution",
    labels=["endpoint"],
    deviation_threshold=0.2,  # 20% shift in distribution
    window_size="1h",
    alert_config={
        "severity": "LOW",
        "message": "API usage pattern drift detected"
    }
)

# Error rate increase
detector.add_comparative_rule(
    metric_name="http_requests_total",
    filters={"status": "5xx"},
    comparison_period="1h",  # Compare to same time yesterday
    threshold=1.5,  # 50% increase
    alert_config={
        "severity": "HIGH",
        "message": "Error rate 50% above baseline"
    }
)
```

### **Security Anomalies**

```python
# Unusual access patterns
detector.add_rate_rule(
    metric_name="auth_attempts_total",
    filters={"status": "failed"},
    rate_threshold=10,  # 10 failures per minute
    window_size="1m",
    alert_config={
        "severity": "CRITICAL",
        "message": "Potential brute force attack"
    }
)

# Data exfiltration detection
detector.add_volume_rule(
    metric_name="data_export_bytes_total",
    volume_threshold=10_000_000,  # 10 MB
    window_size="5m",
    alert_config={
        "severity": "HIGH",
        "message": "Unusual data export volume"
    }
)
```

## 📈 Alert Configuration

### **Severity Levels**

```python
from src.monitoring.anomaly_detection import AlertSeverity

# LOW: Informational, no immediate action required
AlertSeverity.LOW = {
    "color": "blue",
    "notification_channels": ["slack"],
    "escalation_delay": None
}

# MEDIUM: Investigate during business hours
AlertSeverity.MEDIUM = {
    "color": "yellow",
    "notification_channels": ["slack", "email"],
    "escalation_delay": "4h"
}

# HIGH: Investigate immediately
AlertSeverity.HIGH = {
    "color": "orange",
    "notification_channels": ["slack", "email", "pagerduty"],
    "escalation_delay": "30m"
}

# CRITICAL: Wake up on-call engineer
AlertSeverity.CRITICAL = {
    "color": "red",
    "notification_channels": ["slack", "email", "pagerduty", "sms"],
    "escalation_delay": "5m"
}
```

### **Notification Routing**

```python
# Configure notification channels
detector.configure_notifications(
    slack={
        "webhook_url": "https://hooks.slack.com/...",
        "channel": "#aurora-alerts",
        "severities": ["MEDIUM", "HIGH", "CRITICAL"]
    },
    email={
        "smtp_host": "smtp.example.com",
        "recipients": ["ops@example.com"],
        "severities": ["HIGH", "CRITICAL"]
    },
    pagerduty={
        "integration_key": "...",
        "severities": ["CRITICAL"]
    }
)
```

### **Alert Deduplication**

```python
# Prevent alert fatigue
detector.configure_deduplication(
    window="15m",  # Group alerts within 15 minutes
    max_alerts_per_window=3,  # Max 3 notifications per window
    grouping_keys=["metric_name", "severity"]
)
```

## 🔧 Configuration

### **Baseline Learning**

```python
# Learn normal behavior patterns
await detector.establish_baseline(
    duration="7d",  # 7 days of history
    metrics=[
        "http_request_duration_seconds",
        "http_requests_total",
        "process_cpu_seconds_total",
        "process_resident_memory_bytes"
    ]
)

# Automatically adapts to:
# - Daily patterns
# - Weekly patterns (weekend vs weekday)
# - Gradual trends
```

### **Sensitivity Tuning**

```python
# Adjust sensitivity per environment
detector.configure_sensitivity(
    development={
        "zscore_threshold": 4.0,  # Less sensitive
        "alert_severity_multiplier": 0.5  # Downgrade alerts
    },
    staging={
        "zscore_threshold": 3.0,
        "alert_severity_multiplier": 0.75
    },
    production={
        "zscore_threshold": 2.5,  # More sensitive
        "alert_severity_multiplier": 1.0
    }
)
```

## 📊 Monitoring Dashboard

### **Anomaly Timeline**

```python
# Get recent anomalies
anomalies = await detector.get_anomalies(
    time_range="24h",
    severity=["MEDIUM", "HIGH", "CRITICAL"],
    status=["ACTIVE", "RESOLVED"]
)

for anomaly in anomalies:
    print(f"{anomaly.timestamp}: {anomaly.metric_name}")
    print(f"  Expected: {anomaly.expected_value}")
    print(f"  Actual: {anomaly.actual_value}")
    print(f"  Deviation: {anomaly.deviation}σ")
    print(f"  Severity: {anomaly.severity}")
```

### **Detection Metrics**

```python
# Monitor detector performance
stats = await detector.get_statistics(time_range="7d")

print(f"Anomalies detected: {stats.total_anomalies}")
print(f"True positives: {stats.true_positives}")
print(f"False positives: {stats.false_positives}")
print(f"Precision: {stats.precision:.2%}")
print(f"Recall: {stats.recall:.2%}")
```

## 🎯 Best Practices

### **1. Start Conservative**

```python
# Begin with low sensitivity, increase gradually
detector.configure_global_settings(
    zscore_threshold=4.0,  # Start high
    min_data_points=100,   # Require sufficient data
    warmup_period="24h"    # Learn before alerting
)

# Tune based on feedback
```

### **2. Use Multiple Methods**

```python
# Combine methods for robustness
detector.add_ensemble_rule(
    metric_name="http_request_duration_seconds",
    methods=["zscore", "iqr"],
    agreement_threshold=2,  # 2 of 2 must agree
    alert_config={"severity": "HIGH"}
)
```

### **3. Context-Aware Detection**

```python
# Different thresholds for different contexts
detector.add_contextual_rule(
    metric_name="http_request_duration_seconds",
    contexts=[
        {
            "labels": {"endpoint": "/memory/create"},
            "threshold": 2.0  # More tolerant for heavy operation
        },
        {
            "labels": {"endpoint": "/health"},
            "threshold": 4.0  # Very tolerant for health checks
        }
    ]
)
```

### **4. Feedback Loop**

```python
# Mark false positives to improve detection
await detector.mark_anomaly(
    anomaly_id="anom_123",
    classification="false_positive",
    reason="Planned maintenance"
)

# Detector learns and adapts
```

## 📚 Related Pages

- [[R2-Telemetry]] - Telemetry system overview
- [[Distributed-Tracing]] - Request tracing
- [[Metrics-Dashboard]] - Visualization
- [[Telemetry-API]] - API reference

## 🎓 Next Steps

1. Review [[R2-Telemetry]] for telemetry setup
2. Study [[Distributed-Tracing]] for trace analysis
3. Explore [[Metrics-Dashboard]] for visualization
4. Check [[Telemetry-API]] for API access
