# Cost Analytics

Aurora's **Cost Analytics** tracks AI model usage costs with per-request granularity, providing budget management, forecasting, and cost optimization recommendations.

## 🌟 Overview

Cost Analytics provides:

- **Per-Request Tracking**: Token usage and cost per API call
- **Budget Management**: Set limits and alerts
- **Cost Attribution**: Track costs by project, user, or tag
- **Forecasting**: Predict future costs based on trends
- **Optimization Recommendations**: Identify cost-saving opportunities
- **Multi-Model Comparison**: Compare costs across providers

```
┌──────────────────────────────────────────────────────────┐
│               Cost Analytics Engine                       │
└───────────┬──────────────────────────────────────────────┘
            │
    ┌───────┼───────┬────────┬────────┐
    │       │       │        │        │
┌───▼────┐ ┌▼────┐ ┌▼─────┐ ┌▼─────┐ ┌▼──────┐
│Request │ │Token│ │Budget│ │Fore- │ │Reports│
│Tracking│ │Count│ │Limits│ │cast  │ │       │
└────────┘ └─────┘ └──────┘ └──────┘ └───────┘
```

## 🚀 Quick Start

### **Enable Cost Tracking**

```python
from src.integrations.cost_analytics import CostAnalytics

# Initialize analytics
analytics = CostAnalytics()

# Track a request
response = await ai_interface.send_message(
    message="Analyze this data",
    model="claude-sonnet-4",
    context_tag="project_alpha"
)

# Automatic cost calculation
print(f"Input tokens: {response['usage']['input_tokens']}")
print(f"Output tokens: {response['usage']['output_tokens']}")
print(f"Cost: ${response['cost']:.4f}")
```

### **Get Cost Summary**

```python
# Get today's costs
summary = analytics.get_daily_summary()

print(f"Total requests: {summary['request_count']}")
print(f"Total tokens: {summary['total_tokens']:,}")
print(f"Total cost: ${summary['total_cost']:.2f}")
print(f"Average cost/request: ${summary['avg_cost_per_request']:.4f}")
```

## 💰 Cost Breakdown

### **By Model**

```python
# Cost breakdown by model
by_model = analytics.get_cost_by_model(
    start_date="2025-11-01",
    end_date="2025-11-16"
)

for model, stats in by_model.items():
    print(f"\n{model}:")
    print(f"  Requests: {stats['request_count']}")
    print(f"  Total cost: ${stats['total_cost']:.2f}")
    print(f"  % of total: {stats['cost_percentage']:.1f}%")
    print(f"  Avg cost/request: ${stats['avg_cost']:.4f}")
```

**Output Example**:
```
claude-sonnet-4:
  Requests: 1,247
  Total cost: $45.67
  % of total: 62.3%
  Avg cost/request: $0.0366

gpt-4-turbo:
  Requests: 543
  Total cost: $18.34
  % of total: 25.0%
  Avg cost/request: $0.0338

gpt-3.5-turbo:
  Requests: 2,891
  Total cost: $9.32
  % of total: 12.7%
  Avg cost/request: $0.0032
```

### **By Project/Tag**

```python
# Cost attribution by context tag
by_tag = analytics.get_cost_by_tag(period_days=30)

for tag, stats in by_tag.items():
    print(f"\n{tag}:")
    print(f"  Cost: ${stats['total_cost']:.2f}")
    print(f"  Requests: {stats['request_count']}")
```

### **By Time Period**

```python
# Daily cost trend
daily_costs = analytics.get_daily_costs(days=30)

for date, cost in daily_costs.items():
    print(f"{date}: ${cost:.2f}")

# Weekly aggregation
weekly_costs = analytics.get_weekly_costs(weeks=12)

# Monthly aggregation
monthly_costs = analytics.get_monthly_costs(months=6)
```

## 📊 Budget Management

### **Set Budget Limits**

```python
# Global budget limit
analytics.set_budget_limit(
    max_cost_usd=100.0,
    period="monthly"
)

# Per-project limits
analytics.set_project_budget(
    project="project_alpha",
    max_cost_usd=50.0,
    period="monthly"
)

# Per-model limits
analytics.set_model_budget(
    model="claude-sonnet-4",
    max_cost_usd=30.0,
    period="daily"
)
```

### **Budget Alerts**

```python
# Configure alerts
analytics.configure_alerts(
    thresholds=[0.5, 0.75, 0.9, 1.0],  # 50%, 75%, 90%, 100%
    alert_method="email",
    recipients=["admin@example.com"]
)

# Check current budget status
status = analytics.get_budget_status()

print(f"Current spend: ${status['current_spend']:.2f}")
print(f"Budget limit: ${status['budget_limit']:.2f}")
print(f"% used: {status['percent_used']:.1f}%")
print(f"Remaining: ${status['remaining']:.2f}")
print(f"Days left in period: {status['days_remaining']}")
```

### **Budget Enforcement**

```python
# Strict enforcement - reject requests exceeding budget
analytics.enable_budget_enforcement(strict=True)

try:
    response = await ai_interface.send_message(
        message="Query",
        model="gpt-4-turbo"
    )
except BudgetExceededError as e:
    print(f"Budget exceeded: ${e.current_cost:.2f} / ${e.limit:.2f}")
    print(f"Retry after: {e.reset_time}")
```

## 📈 Cost Forecasting

### **Trend Analysis**

```python
# Forecast next month's costs
forecast = analytics.forecast_costs(
    lookback_days=30,
    forecast_days=30
)

print(f"Forecasted cost: ${forecast['predicted_cost']:.2f}")
print(f"Confidence interval: ${forecast['lower_bound']:.2f} - ${forecast['upper_bound']:.2f}")
print(f"Daily average: ${forecast['daily_average']:.2f}")
```

### **Growth Projections**

```python
# Project cost growth
projection = analytics.project_growth(
    current_period_days=30,
    growth_rate=0.15  # 15% monthly growth
)

print(f"Current monthly: ${projection['current_monthly']:.2f}")
print(f"Next month: ${projection['next_month']:.2f}")
print(f"3 months: ${projection['3_months']:.2f}")
print(f"6 months: ${projection['6_months']:.2f}")
print(f"12 months: ${projection['12_months']:.2f}")
```

### **Budget Runway**

```python
# Calculate how long budget will last
runway = analytics.calculate_budget_runway(
    current_budget=1000.0,
    include_forecast=True
)

print(f"Days remaining at current rate: {runway['days_at_current_rate']}")
print(f"Days remaining with forecast: {runway['days_with_forecast']}")
print(f"Recommended top-up: ${runway['recommended_topup']:.2f}")
```

## 💡 Optimization Recommendations

### **Cost Savings Analysis**

```python
# Get optimization recommendations
recommendations = analytics.get_optimization_recommendations()

for rec in recommendations:
    print(f"\nRecommendation: {rec['title']}")
    print(f"Potential savings: ${rec['estimated_savings']:.2f}/month")
    print(f"Impact: {rec['impact']}")  # low, medium, high
    print(f"Effort: {rec['implementation_effort']}")  # low, medium, high
    print(f"Details: {rec['description']}")
```

**Example Recommendations**:
```
Recommendation: Use GPT-3.5-Turbo for simple queries
Potential savings: $23.45/month
Impact: medium
Effort: low
Details: 67% of your queries could use GPT-3.5-Turbo without quality loss

Recommendation: Enable response caching
Potential savings: $15.78/month
Impact: medium
Effort: low
Details: 23% of requests are duplicates that could be cached

Recommendation: Batch processing
Potential savings: $8.92/month
Impact: low
Effort: medium
Details: Group similar requests to reduce overhead
```

### **Model Substitution**

```python
# Find cheaper alternatives
alternatives = analytics.find_model_alternatives(
    current_model="claude-sonnet-4",
    max_quality_loss=0.1  # 10% max quality reduction
)

for alt in alternatives:
    print(f"\nModel: {alt['model']}")
    print(f"Cost savings: ${alt['savings_per_request']:.4f}/request")
    print(f"Quality delta: {alt['quality_delta']:.1%}")
    print(f"Monthly savings: ${alt['monthly_savings']:.2f}")
```

### **Caching Opportunities**

```python
# Identify cacheable queries
cache_analysis = analytics.analyze_caching_opportunities(
    lookback_days=30
)

print(f"Duplicate requests: {cache_analysis['duplicate_percentage']:.1f}%")
print(f"Potential savings: ${cache_analysis['potential_savings']:.2f}/month")
print(f"Recommended cache TTL: {cache_analysis['recommended_ttl_hours']}h")

# Top cacheable queries
for query in cache_analysis['top_cacheable']:
    print(f"\n  Query: {query['query_hash']}")
    print(f"  Occurrences: {query['count']}")
    print(f"  Savings: ${query['savings']:.2f}")
```

## 📉 Cost Anomaly Detection

### **Detect Unusual Spending**

```python
# Detect anomalies
anomalies = analytics.detect_anomalies(
    lookback_days=30,
    sensitivity=2.0  # Standard deviations
)

for anomaly in anomalies:
    print(f"\nAnomaly detected on {anomaly['date']}:")
    print(f"  Expected cost: ${anomaly['expected_cost']:.2f}")
    print(f"  Actual cost: ${anomaly['actual_cost']:.2f}")
    print(f"  Deviation: {anomaly['deviation_percent']:.1f}%")
    print(f"  Likely cause: {anomaly['probable_cause']}")
```

### **Spending Alerts**

```python
# Configure anomaly alerts
analytics.configure_anomaly_alerts(
    threshold_stddev=2.5,
    alert_method="slack",
    webhook_url="https://hooks.slack.com/..."
)
```

## 📊 Reporting

### **Generate Cost Report**

```python
# Comprehensive cost report
report = analytics.generate_cost_report(
    start_date="2025-11-01",
    end_date="2025-11-16",
    format="pdf"  # or "html", "json", "csv"
)

# Report includes:
# - Executive summary
# - Cost breakdown by model
# - Cost breakdown by project
# - Trend analysis
# - Budget status
# - Optimization recommendations

report.save("cost_report_nov_2025.pdf")
```

### **Export Cost Data**

```python
# Export raw data for analysis
data = analytics.export_cost_data(
    start_date="2025-11-01",
    end_date="2025-11-16",
    format="csv"
)

# Columns: timestamp, model, input_tokens, output_tokens, cost, context_tag
data.to_csv("cost_data.csv")
```

### **Dashboard Integration**

```python
# Get data for dashboard visualization
dashboard_data = analytics.get_dashboard_data(period_days=30)

# Returns structured data for charts:
# - Daily cost trend
# - Cost by model (pie chart)
# - Top projects by cost (bar chart)
# - Budget utilization (gauge)
# - Forecast (line chart)
```

## 📚 Related Pages

- [[Unified-AI-Interface]] - Main AI interface
- [[Fallback-Chains]] - Fallback strategies
- [[Models]] - Model pricing comparison
- [[Monitoring-Dashboard]] - System monitoring

## 🎓 Next Steps

1. Review [[Unified-AI-Interface]] for usage tracking
2. Study [[Fallback-Chains]] for cost optimization
3. Explore [[Models]] for pricing details
4. Check [[API-Catalog]] for analytics endpoints
