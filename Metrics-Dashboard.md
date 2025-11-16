# Metrics Dashboard

Comprehensive Prometheus and Grafana-based metrics dashboard for real-time monitoring, visualization, and analysis of Aurora CloudBank Symbolic system health and performance.

## 🌟 Overview

The metrics dashboard provides:
- **Real-time monitoring**: Live system metrics and health status
- **Historical analysis**: Trend analysis and capacity planning
- **Alert visualization**: Active alerts and incident timeline
- **Custom dashboards**: Tailored views for different roles
- **Interactive exploration**: Drill-down and correlation analysis

## 🚀 Quick Start

### **Access Dashboard**

```bash
# Start Prometheus and Grafana
docker-compose up -d prometheus grafana

# Access Grafana
open http://localhost:3000

# Default credentials:
# Username: admin
# Password: admin (change on first login)
```

### **View System Overview**

1. Navigate to **Dashboards** → **Aurora System Overview**
2. Select time range (Last 1 hour, Last 24 hours, etc.)
3. View key metrics:
   - Request rate and latency
   - Error rate
   - System resources (CPU, memory)
   - Active alerts

### **Create Custom Query**

```promql
# Average request latency by endpoint (last 5 minutes)
avg(rate(http_request_duration_seconds_sum[5m])) 
  by (endpoint) 
  / 
avg(rate(http_request_duration_seconds_count[5m])) 
  by (endpoint)
```

## 📊 Dashboard Panels

### **1. System Health Overview**

```
┌────────────────────────────────────────────────────┐
│          Aurora System Health Overview             │
├────────────────────────────────────────────────────┤
│                                                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐       │
│  │ Uptime   │  │ Req/sec  │  │ Avg Lat  │       │
│  │ 99.95%   │  │  1,234   │  │  125ms   │       │
│  └──────────┘  └──────────┘  └──────────┘       │
│                                                    │
│  ┌──────────────────────────────────────────┐    │
│  │      Request Rate (Last 24h)             │    │
│  │  2000 ┤                          ╭─╮     │    │
│  │  1500 ┤              ╭──╮       ╭╯ │     │    │
│  │  1000 ┤         ╭────╯  ╰──╮  ╭╯  │     │    │
│  │   500 ┤    ╭────╯         ╰──╯    │     │    │
│  │     0 └────┴────┴────┴────┴────┴──┴─────│    │
│  │        0h   4h   8h  12h  16h  20h  24h  │    │
│  └──────────────────────────────────────────┘    │
│                                                    │
│  ┌──────────────────────────────────────────┐    │
│  │      Latency Percentiles (Last 1h)       │    │
│  │        p50: 95ms   p95: 250ms            │    │
│  │        p99: 500ms  max: 2.5s             │    │
│  └──────────────────────────────────────────┘    │
│                                                    │
└────────────────────────────────────────────────────┘
```

**Metrics:**
- `up{job="aurora-*"}` - Service availability
- `rate(http_requests_total[5m])` - Request rate
- `histogram_quantile(0.95, http_request_duration_seconds)` - Latency p95

### **2. Resource Utilization**

```promql
# CPU usage per service
avg(rate(process_cpu_seconds_total[5m])) by (service)

# Memory usage per service
process_resident_memory_bytes / 1024 / 1024  # Convert to MB

# Disk I/O
rate(node_disk_read_bytes_total[5m]) + rate(node_disk_written_bytes_total[5m])

# Network traffic
rate(node_network_receive_bytes_total[5m]) + rate(node_network_transmit_bytes_total[5m])
```

**Dashboard Panel:**
```json
{
  "title": "Resource Utilization",
  "panels": [
    {
      "title": "CPU Usage by Service",
      "type": "graph",
      "targets": [
        {
          "expr": "avg(rate(process_cpu_seconds_total[5m])) by (service)",
          "legendFormat": "{{service}}"
        }
      ]
    },
    {
      "title": "Memory Usage by Service",
      "type": "graph",
      "targets": [
        {
          "expr": "process_resident_memory_bytes / 1024 / 1024",
          "legendFormat": "{{service}}"
        }
      ]
    }
  ]
}
```

### **3. Application Metrics**

**Memory System:**
```promql
# Memory tier distribution
aurora_memory_tier_count{tier="ACTIVE"}
aurora_memory_tier_count{tier="WORKING"}
aurora_memory_tier_count{tier="ARCHIVED"}

# Memory operations rate
rate(aurora_memory_operations_total[5m]) by (operation_type)

# Memory capacity
(aurora_memory_tier_count / aurora_memory_tier_capacity) * 100
```

**Quantum System:**
```promql
# Quantum job queue length
aurora_quantum_queue_length

# Quantum job duration
histogram_quantile(0.95, aurora_quantum_job_duration_seconds)

# Backend utilization
rate(aurora_quantum_executions_total[5m]) by (backend)
```

**AI Interface:**
```promql
# Model usage
rate(aurora_ai_requests_total[5m]) by (model)

# Token consumption
rate(aurora_ai_tokens_total[5m]) by (model, type)

# AI cost per hour
sum(rate(aurora_ai_cost_usd[1h]))
```

### **4. Error Tracking**

```promql
# Error rate by endpoint
sum(rate(http_requests_total{status=~"5.."}[5m])) by (endpoint)

# Error ratio
sum(rate(http_requests_total{status=~"5.."}[5m])) 
  / 
sum(rate(http_requests_total[5m]))

# Top errors by type
topk(10, sum(rate(aurora_errors_total[5m])) by (error_type))
```

**Alert Annotation:**
```json
{
  "annotations": [
    {
      "name": "Alerts",
      "datasource": "Prometheus",
      "expr": "ALERTS{alertstate=\"firing\"}",
      "titleFormat": "{{alertname}}",
      "textFormat": "{{annotations.summary}}"
    }
  ]
}
```

## 🎯 Pre-Built Dashboards

### **System Overview Dashboard**

Key metrics for SRE team:
- Service uptime
- Request rate and latency
- Error rate
- Resource utilization
- Active alerts

**Import JSON:**
```json
{
  "dashboard": {
    "title": "Aurora System Overview",
    "uid": "aurora-overview",
    "rows": [
      {
        "title": "Health",
        "panels": [
          {
            "title": "Service Uptime",
            "targets": [{"expr": "up{job=\"aurora-*\"}"}]
          },
          {
            "title": "Request Rate",
            "targets": [{"expr": "sum(rate(http_requests_total[5m]))"}]
          }
        ]
      }
    ]
  }
}
```

### **Memory System Dashboard**

Detailed memory metrics:
- Tier distribution and capacity
- Operation rates and latency
- Quantum state metrics
- Compression efficiency

### **Quantum System Dashboard**

Quantum-specific metrics:
- Job queue length and wait time
- Backend utilization and performance
- Circuit complexity distribution
- Success/failure rates

### **AI Interface Dashboard**

AI usage and costs:
- Model selection distribution
- Token consumption trends
- Cost tracking and forecasting
- Fallback chain activations

### **Business Metrics Dashboard**

High-level KPIs for leadership:
- Total requests and users
- System reliability (SLA)
- Cost efficiency
- Performance trends

## 📈 Custom Visualizations

### **Heatmap: Latency by Hour and Day**

```promql
# Query for heatmap
histogram_quantile(0.95, 
  sum(rate(http_request_duration_seconds_bucket[1h])) 
  by (le, day_of_week, hour_of_day)
)
```

**Visualization:**
```
         Hour of Day
       0  4  8  12 16 20
Mon  [ ▓▒░░░░▒▓▓▒░░ ]
Tue  [ ▓▒░░░░▒▓▓▒░░ ]
Wed  [ ▓▒░░░░▒▓▓▓▒░ ]
Thu  [ ▓▒░░░░▒▓▓▒░░ ]
Fri  [ ▓▒░░░░▒▓▓▓▓▒ ]
Sat  [ ░░░░░░░▒▓▒░░ ]
Sun  [ ░░░░░░░▒▓▒░░ ]

Legend: ░ <100ms  ▒ 100-200ms  ▓ >200ms
```

### **Correlation Matrix**

```promql
# Correlate memory usage with latency
{
  "x_axis": "process_resident_memory_bytes",
  "y_axis": "http_request_duration_seconds",
  "visualization": "scatter_plot"
}
```

### **Anomaly Overlay**

```promql
# Show normal range with anomalies highlighted
http_request_duration_seconds
  and
anomaly_score > 0.9  # Highlight anomalies
```

## 🔔 Alert Integration

### **Alert Rules in Grafana**

```yaml
# Grafana alert rule
alert: HighLatency
expr: histogram_quantile(0.95, http_request_duration_seconds) > 1.0
for: 5m
labels:
  severity: warning
annotations:
  summary: "High latency detected"
  description: "P95 latency is {{ $value }}s"
```

### **Alert Notification Channels**

```bash
# Configure Slack notifications
curl -X POST http://localhost:3000/api/alert-notifications \
  -H "Authorization: Bearer $GRAFANA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Slack Alerts",
    "type": "slack",
    "isDefault": true,
    "settings": {
      "url": "https://hooks.slack.com/services/...",
      "channel": "#aurora-alerts"
    }
  }'
```

## 🛠️ Configuration

### **Prometheus Scrape Config**

```yaml
# prometheus.yml
scrape_configs:
  - job_name: 'aurora-api'
    static_configs:
      - targets: ['localhost:8000']
    metrics_path: '/metrics'
    scrape_interval: 15s
    scrape_timeout: 10s

  - job_name: 'aurora-memory'
    static_configs:
      - targets: ['localhost:8001']
    metrics_path: '/metrics'
    
  - job_name: 'aurora-quantum'
    static_configs:
      - targets: ['localhost:8002']
    metrics_path: '/metrics'
```

### **Grafana Data Source**

```bash
# Add Prometheus data source via API
curl -X POST http://localhost:3000/api/datasources \
  -H "Authorization: Bearer $GRAFANA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Aurora Prometheus",
    "type": "prometheus",
    "url": "http://prometheus:9090",
    "access": "proxy",
    "isDefault": true
  }'
```

### **Dashboard Variables**

```json
{
  "templating": {
    "list": [
      {
        "name": "service",
        "type": "query",
        "datasource": "Prometheus",
        "query": "label_values(up, service)",
        "multi": true,
        "includeAll": true
      },
      {
        "name": "environment",
        "type": "custom",
        "options": ["development", "staging", "production"]
      },
      {
        "name": "time_range",
        "type": "interval",
        "options": ["5m", "15m", "1h", "6h", "24h", "7d"]
      }
    ]
  }
}
```

## 📊 Performance Optimization

### **Query Optimization**

```promql
# ❌ Inefficient (high cardinality)
http_request_duration_seconds{endpoint=~".*"}

# ✅ Efficient (specific labels)
http_request_duration_seconds{endpoint="/memory/create", method="POST"}

# ✅ Efficient (aggregation)
sum(rate(http_request_duration_seconds[5m])) by (endpoint)
```

### **Recording Rules**

```yaml
# prometheus-rules.yml
groups:
  - name: aurora_recording_rules
    interval: 30s
    rules:
      # Pre-compute expensive queries
      - record: aurora:request_rate_5m
        expr: sum(rate(http_requests_total[5m])) by (service)
      
      - record: aurora:latency_p95_5m
        expr: histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le, endpoint))
      
      - record: aurora:error_rate_5m
        expr: |
          sum(rate(http_requests_total{status=~"5.."}[5m])) by (service)
          /
          sum(rate(http_requests_total[5m])) by (service)
```

### **Data Retention**

```yaml
# prometheus.yml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

storage:
  tsdb:
    retention.time: 30d  # Keep 30 days of data
    retention.size: 100GB  # Or 100GB max
```

## 📱 Mobile Access

### **Grafana Mobile App**

1. Download Grafana Mobile app (iOS/Android)
2. Add server: `http://your-server:3000`
3. Login with credentials
4. Access dashboards on the go

### **Responsive Dashboards**

```json
{
  "panels": [
    {
      "gridPos": {
        "h": 8,
        "w": 12,
        "x": 0,
        "y": 0
      },
      "options": {
        "responsive": true
      }
    }
  ]
}
```

## 📚 Related Pages

- [[R2-Telemetry]] - Telemetry system overview
- [[Distributed-Tracing]] - Request tracing
- [[Anomaly-Detection]] - Anomaly detection
- [[Telemetry-API]] - Programmatic API

## 🎓 Next Steps

1. Review [[R2-Telemetry]] for metric collection
2. Study [[Distributed-Tracing]] for trace correlation
3. Explore [[Anomaly-Detection]] for alerts
4. Check [[Telemetry-API]] for automation
