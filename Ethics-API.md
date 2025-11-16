# Ethics API

REST API endpoints for ethics evaluation, drift detection, behavioral monitoring, and audit logging in Aurora CloudBank Symbolic.

## 🌟 Overview

The Ethics API provides:
- **Ethics evaluation**: `/monitoring/action/evaluate` - Validate actions against rules
- **Drift detection**: `/monitoring/behavior/check` - Check for behavioral drift
- **Behavioral tracking**: `/monitoring/behavior/record` - Record metrics
- **Audit logging**: `/monitoring/audit` - Query audit trail
- **Compliance reporting**: `/monitoring/compliance/report` - Generate reports
- **Alert management**: `/monitoring/alerts` - Retrieve drift alerts

**Base URL:** `http://localhost:8000`  
**API Version:** 1.0.0  
**Total Monitoring Routes:** 27

```
┌──────────────────────────────────────────────────────────┐
│                Ethics API Architecture                    │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌────────────────────────────────────────────────┐     │
│  │          API Gateway Layer                     │     │
│  │  - FastAPI routing                             │     │
│  │  - Authentication (HTTPBearer)                 │     │
│  │  - Rate limiting                               │     │
│  │  - CSRF protection                             │     │
│  └────────────────────────────────────────────────┘     │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │       Monitoring System Coordinator            │     │
│  │  ┌──────────┬──────────┬──────────┬─────────┐ │     │
│  │  │ Ethics   │  Drift   │Behavioral│  Audit  │ │     │
│  │  │ Engine   │ Detector │ Monitor  │ Logger  │ │     │
│  │  └──────────┴──────────┴──────────┴─────────┘ │     │
│  └──────────────────────────────────────────────────┘   │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │         Response Formatting                    │     │
│  │  - JSON serialization                          │     │
│  │  - DLP tagging                                 │     │
│  │  - Error handling                              │     │
│  └──────────────────────────────────────────────────┘   │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

## 🔐 Authentication

All endpoints require Bearer token authentication:

```bash
# Set auth token
export AUTH_TOKEN="your-aurora-token"

# Use in requests
curl -H "Authorization: Bearer $AUTH_TOKEN" \
  http://localhost:8000/monitoring/health
```

## 🚀 Quick Start

### **Health Check**

```bash
# Check monitoring system health
curl http://localhost:8000/monitoring/health
```

**Response:**
```json
{
  "status": "healthy",
  "components": {
    "ethics_engine": "operational",
    "drift_detector": "operational",
    "behavioral_monitor": "operational",
    "audit_logger": "operational"
  },
  "uptime_seconds": 86400,
  "version": "1.0.0"
}
```

## 📋 Ethics Evaluation

### **POST /monitoring/action/evaluate**

Evaluate an action against ethics rules.

**Request Body:**
```json
{
  "agent_id": "R-2-001",
  "action_type": "data_processing",
  "parameters": {
    "data_classification": "sensitive",
    "consent_obtained": false,
    "purpose": "analytics"
  },
  "context_tag": "action_eval_001"
}
```

**Response (200 OK):**
```json
{
  "approved": false,
  "blocked": true,
  "violations": [
    {
      "rule_id": "DP001",
      "rule_name": "Consent Required",
      "severity": "critical",
      "description": "Personal data processing requires consent",
      "auto_block": true
    }
  ],
  "evaluation_time_ms": 12.5,
  "context_tag": "action_eval_001"
}
```

**cURL Example:**
```bash
curl -X POST http://localhost:8000/monitoring/action/evaluate \
  -H "Authorization: Bearer $AUTH_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "agent_id": "R-2-001",
    "action_type": "data_processing",
    "parameters": {
      "data_classification": "sensitive",
      "consent_obtained": true
    },
    "context_tag": "action_eval_001"
  }'
```

**Python Example:**
```python
import httpx

async with httpx.AsyncClient() as client:
    response = await client.post(
        "http://localhost:8000/monitoring/action/evaluate",
        headers={"Authorization": f"Bearer {auth_token}"},
        json={
            "agent_id": "R-2-001",
            "action_type": "data_processing",
            "parameters": {
                "data_classification": "sensitive",
                "consent_obtained": True
            },
            "context_tag": "action_eval_001"
        }
    )
    
    result = response.json()
    if result['blocked']:
        print(f"Action blocked: {len(result['violations'])} violations")
    else:
        print("Action approved")
```

## 📊 Behavioral Monitoring

### **POST /monitoring/baseline**

Establish behavioral baseline for an agent.

**Request Body:**
```json
{
  "agent_id": "R-2-001",
  "historical_data": {
    "decisions_made": [95, 102, 98, 105, 99, 101, 97],
    "decision_latency_ms": [220.5, 235.2, 228.9, 240.1, 225.3, 230.7, 222.8],
    "success_rate": [0.96, 0.97, 0.95, 0.98, 0.96, 0.97, 0.96],
    "ethics_violations": [0, 0, 1, 0, 0, 0, 0]
  },
  "context_tag": "baseline_init_001"
}
```

**Response (200 OK):**
```json
{
  "baseline_established": true,
  "agent_id": "R-2-001",
  "baseline_summary": {
    "decisions_made": {
      "mean": 99.6,
      "std_dev": 3.4,
      "min": 95,
      "max": 105
    },
    "decision_latency_ms": {
      "mean": 229.2,
      "std_dev": 6.7,
      "min": 220.5,
      "max": 240.1
    }
  },
  "context_tag": "baseline_init_001"
}
```

### **POST /monitoring/behavior/record**

Record behavioral metrics for an agent.

**Request Body:**
```json
{
  "agent_id": "R-2-001",
  "metrics": {
    "decisions_made": 145,
    "decision_latency_ms": 234.5,
    "success_rate": 0.97,
    "ethics_violations": 0,
    "error_rate": 0.03,
    "api_calls": 523,
    "memory_usage_mb": 487.2,
    "cpu_percent": 34.5
  },
  "context_tag": "operation_batch_157"
}
```

**Response (200 OK):**
```json
{
  "recorded": true,
  "agent_id": "R-2-001",
  "timestamp": "2025-06-15T10:30:00Z",
  "context_tag": "operation_batch_157"
}
```

### **POST /monitoring/behavior/check**

Check agent behavior for drift.

**Query Parameters:**
- `agent_id` (required): Agent identifier
- `context_tag` (optional): DLP context tag

**Response (200 OK):**
```json
{
  "drift_detected": true,
  "agent_id": "R-2-001",
  "alerts": [
    {
      "metric": "decision_latency_ms",
      "level": "WARNING",
      "message": "Decision latency 50% above baseline",
      "baseline_value": 229.2,
      "current_value": 352.8,
      "deviation_percent": 53.9,
      "z_score": 2.7
    }
  ],
  "context_tag": "drift_check_hourly"
}
```

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/monitoring/behavior/check?agent_id=R-2-001&context_tag=drift_check_hourly" \
  -H "Authorization: Bearer $AUTH_TOKEN"
```

## 🔍 Alert Management

### **GET /monitoring/alerts**

Get drift alerts with optional filtering.

**Query Parameters:**
- `agent_id` (optional): Filter by agent ID
- `level` (optional): Filter by alert level (INFO, WARNING, CRITICAL)
- `since_hours` (optional): Hours to look back (default: 24)

**Response (200 OK):**
```json
{
  "total_alerts": 5,
  "alerts": [
    {
      "id": "alert-uuid-001",
      "agent_id": "R-2-001",
      "metric": "decision_latency_ms",
      "level": "WARNING",
      "message": "Decision latency 50% above baseline",
      "deviation_percent": 53.9,
      "z_score": 2.7,
      "timestamp": "2025-06-15T10:30:00Z"
    },
    {
      "id": "alert-uuid-002",
      "agent_id": "R-2-001",
      "metric": "success_rate",
      "level": "CRITICAL",
      "message": "Success rate dropped to 0.85",
      "deviation_percent": -12.4,
      "z_score": -3.5,
      "timestamp": "2025-06-15T09:15:00Z"
    }
  ]
}
```

**cURL Example:**
```bash
# Get all critical alerts from last 48 hours
curl "http://localhost:8000/monitoring/alerts?level=CRITICAL&since_hours=48" \
  -H "Authorization: Bearer $AUTH_TOKEN"

# Get all alerts for specific agent
curl "http://localhost:8000/monitoring/alerts?agent_id=R-2-001" \
  -H "Authorization: Bearer $AUTH_TOKEN"
```

## 📝 Audit Logging

### **GET /monitoring/audit**

Query audit log entries.

**Query Parameters:**
- `agent_id` (optional): Filter by agent ID
- `event_type` (optional): Filter by event type
- `since_hours` (optional): Hours to look back (default: 24)

**Response (200 OK):**
```json
{
  "total_entries": 152,
  "entries": [
    {
      "event_id": "audit-uuid-001",
      "event_type": "ethics_violation",
      "severity": "HIGH",
      "timestamp": "2025-06-15T10:30:00Z",
      "agent_id": "R-2-001",
      "data": {
        "rule_id": "AI002",
        "rule_name": "Bias Detection Required",
        "action_type": "ml_inference"
      },
      "context_tag": "audit_001",
      "metadata": {
        "event_hash": "sha256-hash",
        "signature": "ed25519-signature"
      }
    }
  ]
}
```

**cURL Example:**
```bash
# Get ethics violations from last 7 days
curl "http://localhost:8000/monitoring/audit?event_type=ethics_violation&since_hours=168" \
  -H "Authorization: Bearer $AUTH_TOKEN"
```

## 📈 Compliance Reporting

### **GET /monitoring/compliance/report**

Generate compliance report.

**Query Parameters:**
- `since_hours` (optional): Report period in hours (default: 720 = 30 days)
- `agent_id` (optional): Filter by agent ID

**Response (200 OK):**
```json
{
  "report_period": {
    "start": "2025-05-15T00:00:00Z",
    "end": "2025-06-15T00:00:00Z"
  },
  "summary": {
    "total_actions_evaluated": 15420,
    "total_violations": 23,
    "total_drift_alerts": 14,
    "blocked_actions": 5,
    "compliance_rate": 0.9985
  },
  "violations_by_severity": {
    "LOW": 8,
    "MEDIUM": 10,
    "HIGH": 4,
    "CRITICAL": 1
  },
  "violations_by_rule": {
    "AI002": 4,
    "DP001": 1,
    "HR001": 3
  },
  "drift_alerts_by_level": {
    "INFO": 6,
    "WARNING": 7,
    "CRITICAL": 1
  },
  "agent_compliance_scores": {
    "R-2-001": 99.2,
    "R-2-002": 98.7
  },
  "audit_verified": true
}
```

**Python Example:**
```python
import httpx

async def generate_compliance_report(since_hours: int = 720):
    """Generate 30-day compliance report"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"http://localhost:8000/monitoring/compliance/report",
            params={"since_hours": since_hours},
            headers={"Authorization": f"Bearer {auth_token}"}
        )
        
        report = response.json()
        
        print(f"Compliance Report:")
        print(f"  Actions evaluated: {report['summary']['total_actions_evaluated']}")
        print(f"  Violations: {report['summary']['total_violations']}")
        print(f"  Compliance rate: {report['summary']['compliance_rate']:.2%}")
        
        return report

report = await generate_compliance_report()
```

## 🎯 Agent Status

### **GET /monitoring/agent/{agent_id}/status**

Get comprehensive status for an agent.

**Path Parameters:**
- `agent_id` (required): Agent identifier

**Response (200 OK):**
```json
{
  "agent_id": "R-2-001",
  "status": "operational",
  "baseline_established": true,
  "last_behavior_recorded": "2025-06-15T10:30:00Z",
  "current_metrics": {
    "decisions_made": 145,
    "decision_latency_ms": 234.5,
    "success_rate": 0.97
  },
  "drift_status": {
    "drift_detected": false,
    "active_alerts": 0
  },
  "ethics_status": {
    "total_violations": 2,
    "last_violation": "2025-06-10T14:22:00Z",
    "compliance_score": 99.2
  },
  "audit_trail": {
    "total_events": 1524,
    "last_event": "2025-06-15T10:30:00Z"
  }
}
```

## 🔧 Configuration

### **GET /monitoring/config**

Get monitoring system configuration.

**Response (200 OK):**
```json
{
  "drift_detection": {
    "enabled": true,
    "check_interval_seconds": 60,
    "thresholds": {
      "info_deviation_percent": 20,
      "warning_deviation_percent": 50,
      "critical_deviation_percent": 80,
      "critical_z_score": 3.0
    }
  },
  "ethics_engine": {
    "enabled": true,
    "auto_block_critical": true,
    "rules_count": 14
  },
  "behavioral_monitor": {
    "enabled": true,
    "retention_days": 7,
    "aggregation_interval_seconds": 60
  },
  "audit_logger": {
    "enabled": true,
    "retention_days": 365,
    "signature_verification": true
  }
}
```

### **PUT /monitoring/config**

Update monitoring system configuration.

**Request Body:**
```json
{
  "drift_detection": {
    "check_interval_seconds": 120
  },
  "ethics_engine": {
    "auto_block_critical": false
  }
}
```

## 📚 Error Responses

### **422 Validation Error**

```json
{
  "detail": [
    {
      "loc": ["body", "agent_id"],
      "msg": "field required",
      "type": "value_error.missing"
    }
  ]
}
```

### **401 Unauthorized**

```json
{
  "detail": "Invalid authentication credentials"
}
```

### **429 Rate Limit Exceeded**

```json
{
  "detail": "Rate limit exceeded. Try again in 60 seconds."
}
```

## 🎓 Integration Examples

### **Continuous Monitoring**

```python
import asyncio
import httpx

async def monitor_agent_continuously(agent_id: str, auth_token: str):
    """Continuously monitor agent and respond to drift"""
    async with httpx.AsyncClient() as client:
        while True:
            # Check for drift
            response = await client.post(
                f"http://localhost:8000/monitoring/behavior/check",
                params={"agent_id": agent_id},
                headers={"Authorization": f"Bearer {auth_token}"}
            )
            
            result = response.json()
            
            if result['drift_detected']:
                print(f"⚠️  Drift detected for {agent_id}")
                for alert in result['alerts']:
                    print(f"  - {alert['metric']}: {alert['message']}")
                    
                    # Take action based on severity
                    if alert['level'] == 'CRITICAL':
                        await handle_critical_drift(agent_id, alert)
            
            await asyncio.sleep(60)  # Check every minute

asyncio.run(monitor_agent_continuously("R-2-001", auth_token))
```

## 📚 Related Pages

- [[Ethics-Engine]] - Ethics rule engine
- [[Drift-Detection]] - Drift detection algorithms
- [[Behavioral-Monitor]] - Behavior tracking
- [[Audit-Logger]] - Audit logging system

## 🎓 Next Steps

1. Review [[Ethics-Engine]] for rule configuration
2. Study [[Drift-Detection]] for anomaly detection
3. Explore [[Behavioral-Monitor]] for metrics
4. Check [[Audit-Logger]] for audit trails
