# Audit Logger

Immutable audit trail system with cryptographic signing and hash-chain verification for Aurora CloudBank Symbolic.

## 🌟 Overview

The Audit Logger provides:
- **Immutable records**: Tamper-proof audit trail
- **Cryptographic signing**: Ed25519 signatures for authenticity
- **Hash-chain verification**: Blockchain-inspired integrity checking
- **Comprehensive coverage**: All monitoring events logged
- **Compliance ready**: Meet audit and regulatory requirements

```
┌──────────────────────────────────────────────────────────┐
│              Audit Logger Architecture                    │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌────────────────────────────────────────────────┐     │
│  │         Event Recording                        │     │
│  │  ┌──────────────────────────────────────┐     │     │
│  │  │  Audit Events                        │     │     │
│  │  │  - Ethics violations                 │     │     │
│  │  │  - Drift alerts                      │     │     │
│  │  │  - Configuration changes             │     │     │
│  │  │  - Access attempts                   │     │     │
│  │  │  - System state changes              │     │     │
│  │  └──────────────────────────────────────┘     │     │
│  └────────────────────────────────────────────────┘     │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │       Cryptographic Processing                 │     │
│  │  ┌──────────────────────────────────────┐     │     │
│  │  │  1. Serialize Event                  │     │     │
│  │  │     JSON → Canonical Format          │     │     │
│  │  └─────────────┬────────────────────────┘     │     │
│  │                │                                │     │
│  │  ┌─────────────▼────────────────────────┐     │     │
│  │  │  2. Hash with SHA-256                │     │     │
│  │  │     event_hash = SHA256(data)        │     │     │
│  │  └─────────────┬────────────────────────┘     │     │
│  │                │                                │     │
│  │  ┌─────────────▼────────────────────────┐     │     │
│  │  │  3. Chain with Previous              │     │     │
│  │  │     chained_hash = SHA256(           │     │     │
│  │  │       event_hash + prev_hash         │     │     │
│  │  │     )                                 │     │     │
│  │  └─────────────┬────────────────────────┘     │     │
│  │                │                                │     │
│  │  ┌─────────────▼────────────────────────┐     │     │
│  │  │  4. Sign with Ed25519                │     │     │
│  │  │     signature = sign(chained_hash)   │     │     │
│  │  └────────────────────────────────────── │     │     │
│  └──────────────────────────────────────────────────┘   │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │           Hash Chain Storage                   │     │
│  │  ┌────────┬────────┬────────┬────────┐        │     │
│  │  │Block 0 │Block 1 │Block 2 │Block N │        │     │
│  │  │hash: A │hash: B │hash: C │hash: Z │        │     │
│  │  │prev: - │prev: A │prev: B │prev: Y │        │     │
│  │  │sig: SA │sig: SB │sig: SC │sig: SZ │        │     │
│  │  └────────┴────────┴────────┴────────┘        │     │
│  └──────────────────────────────────────────────────┘   │
│                        │                                  │
│  ┌─────────────────────▼──────────────────────────┐     │
│  │        Verification & Queries                  │     │
│  │  - Verify chain integrity                      │     │
│  │  - Validate signatures                         │     │
│  │  - Query by time/agent/event                   │     │
│  │  - Export compliance reports                   │     │
│  └──────────────────────────────────────────────────┘   │
│                                                           │
└──────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### **Initialize Logger**

```python
from src.monitoring.audit_logger import AuditLogger

# Initialize with cryptographic keys
logger = AuditLogger(
    storage_path="./audit_logs/",
    signing_key_path="./keys/audit_signing.key",
    enable_encryption=True
)
```

### **Log Audit Event**

```python
from datetime import datetime

# Log ethics violation
logger.log_event(
    event_type="ethics_violation",
    severity="HIGH",
    agent_id="R-2-001",
    data={
        'rule_id': 'AI002',
        'rule_name': 'Bias Detection Required',
        'action_type': 'ml_inference',
        'violation_details': 'Bias check failed for demographic parity'
    },
    context_tag="audit_001",
    timestamp=datetime.utcnow()
)
```

## 📋 Audit Event Types

### **Event Categories**

```python
# Ethics & Compliance
'ethics_violation'       # Ethics rule violated
'compliance_check'       # Compliance verification performed
'policy_change'          # Ethics policy updated

# Behavioral Monitoring
'drift_alert'           # Behavioral drift detected
'anomaly_detected'      # Statistical anomaly found
'baseline_updated'      # New baseline established

# System Events
'configuration_change'  # System configuration modified
'access_granted'        # Authentication successful
'access_denied'         # Authentication failed
'permission_check'      # Authorization check performed

# Agent Actions
'action_evaluated'      # Action evaluated by ethics engine
'action_blocked'        # Action blocked due to violation
'action_approved'       # Action approved

# Data Operations
'data_access'          # Data read operation
'data_modification'    # Data write operation
'data_export'          # Data exported
'data_deletion'        # Data deleted
```

### **Event Structure**

```python
audit_event = {
    'event_id': 'uuid-string',
    'event_type': 'ethics_violation',
    'severity': 'HIGH',
    'timestamp': '2025-06-15T10:30:00Z',
    'agent_id': 'R-2-001',
    'context_tag': 'audit_001',
    'data': {
        # Event-specific data
        'rule_id': 'AI002',
        'details': '...'
    },
    'metadata': {
        'event_hash': 'sha256-hash',
        'previous_hash': 'sha256-hash',
        'chained_hash': 'sha256-hash',
        'signature': 'ed25519-signature',
        'chain_index': 42
    }
}
```

## 🔐 Cryptographic Features

### **Hash Chain**

```python
# Verify hash chain integrity
verification = logger.verify_chain_integrity()

if verification['valid']:
    print("✅ Audit log integrity verified")
    print(f"Total events: {verification['total_events']}")
    print(f"Chain length: {verification['chain_length']}")
else:
    print("❌ Audit log integrity violation detected!")
    print(f"First break at: {verification['break_at_index']}")
    print(f"Expected hash: {verification['expected_hash']}")
    print(f"Actual hash: {verification['actual_hash']}")
```

### **Signature Verification**

```python
# Verify all signatures
signature_check = logger.verify_all_signatures()

print(f"Total events: {signature_check['total']}")
print(f"Valid signatures: {signature_check['valid']}")
print(f"Invalid signatures: {signature_check['invalid']}")

if signature_check['invalid'] > 0:
    print("⚠️  Invalid signatures detected:")
    for event_id in signature_check['invalid_events']:
        print(f"  - {event_id}")
```

### **Tamper Detection**

```python
# Check for tampering
tamper_check = logger.check_tampering(
    start_date=datetime.utcnow() - timedelta(days=7)
)

if tamper_check['tampered']:
    print("🚨 TAMPERING DETECTED!")
    print(f"Affected events: {len(tamper_check['affected_events'])}")
    
    for event in tamper_check['affected_events']:
        print(f"Event ID: {event['event_id']}")
        print(f"  Issue: {event['issue_type']}")
        print(f"  Timestamp: {event['timestamp']}")
else:
    print("✅ No tampering detected")
```

## 🔍 Query & Search

### **Query by Time Range**

```python
from datetime import datetime, timedelta

# Get last 24 hours of audit events
recent_events = logger.query_events(
    start_time=datetime.utcnow() - timedelta(hours=24),
    end_time=datetime.utcnow()
)

print(f"Found {len(recent_events)} events in last 24 hours")

for event in recent_events:
    print(f"{event['timestamp']}: {event['event_type']}")
    print(f"  Agent: {event['agent_id']}")
    print(f"  Severity: {event['severity']}")
```

### **Query by Agent**

```python
# Get all events for specific agent
agent_events = logger.query_events(
    agent_id="R-2-001",
    start_time=datetime.utcnow() - timedelta(days=7)
)

# Group by event type
from collections import defaultdict
by_type = defaultdict(int)

for event in agent_events:
    by_type[event['event_type']] += 1

print(f"Agent R-2-001 activity (7 days):")
for event_type, count in by_type.items():
    print(f"  {event_type}: {count}")
```

### **Query by Event Type**

```python
# Get all ethics violations
violations = logger.query_events(
    event_type="ethics_violation",
    start_time=datetime.utcnow() - timedelta(days=30)
)

# Analyze violations
high_severity = [v for v in violations if v['severity'] == 'HIGH']
critical_severity = [v for v in violations if v['severity'] == 'CRITICAL']

print(f"Ethics violations (30 days):")
print(f"  Total: {len(violations)}")
print(f"  High: {len(high_severity)}")
print(f"  Critical: {critical_severity}")
```

### **Advanced Queries**

```python
# Complex query with multiple filters
events = logger.query_events(
    event_type=["ethics_violation", "action_blocked"],
    severity=["HIGH", "CRITICAL"],
    agent_id="R-2-001",
    start_time=datetime.utcnow() - timedelta(days=7),
    context_tags=["production_*"]  # Wildcard support
)

# Search event data
search_results = logger.search_events(
    query="bias detection",
    fields=['data', 'event_type'],
    start_time=datetime.utcnow() - timedelta(days=30)
)
```

## 📊 Compliance Reporting

### **Generate Compliance Report**

```python
# Generate comprehensive compliance report
report = logger.generate_compliance_report(
    start_date=datetime.utcnow() - timedelta(days=30),
    end_date=datetime.utcnow(),
    include_agents=["R-2-001", "R-2-002"],
    report_format="json"  # or "pdf", "html"
)

print("Compliance Report Summary:")
print(f"Report Period: {report['period']['start']} to {report['period']['end']}")
print(f"Total Events: {report['summary']['total_events']}")
print(f"Ethics Violations: {report['summary']['ethics_violations']}")
print(f"Drift Alerts: {report['summary']['drift_alerts']}")
print(f"Access Denials: {report['summary']['access_denied']}")
print(f"Chain Integrity: {report['integrity']['status']}")
print(f"Signature Validity: {report['integrity']['signatures_valid']}")
```

### **Export for Audit**

```python
# Export audit log for external auditing
export = logger.export_audit_log(
    start_date=datetime.utcnow() - timedelta(days=90),
    format="json",
    include_signatures=True,
    include_hashes=True,
    verify_integrity=True
)

# Save to file
with open('audit_export_q2_2025.json', 'w') as f:
    json.dump(export, f, indent=2)

print(f"Exported {export['total_events']} events")
print(f"Integrity verified: {export['integrity_verified']}")
```

### **Compliance Metrics**

```python
# Calculate compliance metrics
metrics = logger.calculate_compliance_metrics(
    time_period=timedelta(days=30)
)

print("Compliance Metrics (30 days):")
print(f"  Violation rate: {metrics['violation_rate']:.2%}")
print(f"  Drift incidents: {metrics['drift_incidents']}")
print(f"  Average response time: {metrics['avg_response_time_minutes']:.1f}min")
print(f"  Audit completeness: {metrics['audit_completeness']:.2%}")
print(f"  Data integrity: {metrics['data_integrity']:.2%}")
```

## 🔧 Configuration

### **Retention Policy**

```python
# Configure retention
logger.configure_retention(
    retention_days=365,     # Keep 1 year
    archive_after_days=90,  # Archive after 3 months
    compression=True,       # Compress archived logs
    immutable_period=30     # Cannot delete logs < 30 days old
)

# Check retention status
status = logger.get_retention_status()
print(f"Active logs: {status['active_count']}")
print(f"Archived logs: {status['archived_count']}")
print(f"Total size: {status['total_size_mb']:.2f} MB")
```

### **Signing Keys**

```python
# Generate new signing key pair
public_key, private_key = logger.generate_key_pair()

# Rotate signing keys (maintains chain integrity)
logger.rotate_signing_keys(
    new_private_key=private_key,
    effective_date=datetime.utcnow()
)

# Export public key for verification
logger.export_public_key(output_path="./audit_public_key.pem")
```

### **Notification Hooks**

```python
# Register notification for critical events
async def critical_event_handler(event):
    """Handle critical audit events"""
    await send_alert(
        subject=f"Critical Audit Event: {event['event_type']}",
        body=f"Agent {event['agent_id']}: {event['data']}",
        urgency="high"
    )

logger.register_hook(
    event_types=["ethics_violation", "access_denied"],
    severity_levels=["CRITICAL"],
    handler=critical_event_handler
)
```

## 📈 Monitoring Integration

### **Log Monitoring Events**

```python
# Log drift detection
logger.log_event(
    event_type="drift_alert",
    severity="WARNING",
    agent_id="R-2-001",
    data={
        'metric': 'decision_latency_ms',
        'baseline_value': 220.5,
        'current_value': 352.8,
        'deviation_percent': 60.0,
        'z_score': 3.2
    },
    context_tag="drift_check_hourly"
)

# Log ethics evaluation
logger.log_event(
    event_type="action_evaluated",
    severity="INFO",
    agent_id="R-2-001",
    data={
        'action_type': 'data_processing',
        'violations_found': 0,
        'evaluation_time_ms': 12.5
    },
    context_tag="ethics_eval_batch_42"
)
```

### **Audit Trail for Configuration**

```python
# Log configuration changes
logger.log_event(
    event_type="configuration_change",
    severity="MEDIUM",
    agent_id="admin",
    data={
        'component': 'ethics_engine',
        'parameter': 'auto_block_critical',
        'old_value': True,
        'new_value': False,
        'changed_by': 'admin@example.com'
    },
    context_tag="config_update_001"
)
```

## 📚 Related Pages

- [[Drift-Detection]] - Behavioral drift detection
- [[Ethics-Engine]] - Ethics compliance
- [[Behavioral-Monitor]] - Behavior tracking
- [[Ethics-API]] - REST API reference

## 🎓 Next Steps

1. Review [[Ethics-Engine]] for compliance monitoring
2. Explore [[Drift-Detection]] for anomaly detection
3. Study [[Behavioral-Monitor]] for metric collection
4. Check [[Ethics-API]] for API integration
