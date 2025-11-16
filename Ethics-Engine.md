# Ethics Engine

Rule-based ethics compliance engine for evaluating agent actions, detecting violations, and enforcing ethical boundaries in Aurora CloudBank Symbolic.

## 🌟 Overview

The Ethics Engine provides:
- **Rule-based validation**: Configure ethics rules via JSON/YAML
- **Multi-severity classification**: Low, Medium, High, Critical violations
- **Automatic blocking**: Critical violations block actions automatically
- **Custom evaluators**: Extensible condition checking
- **Violation tracking**: Historical violation database

```
┌─────────────────────────────────────────────────────────┐
│              Ethics Engine Architecture                  │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────────────────────────────────────┐      │
│  │          Ethics Rules Database               │      │
│  │  ┌────────────────────────────────────┐     │      │
│  │  │  validation_rules.json             │     │      │
│  │  │  - AI Ethics (5 rules)             │     │      │
│  │  │  - Data Privacy (4 rules)          │     │      │
│  │  │  - Human Rights (3 rules)          │     │      │
│  │  │  - Resource Allocation (2 rules)   │     │      │
│  │  └────────────────────────────────────┘     │      │
│  └──────────────────────────────────────────────┘      │
│                        │                                 │
│  ┌─────────────────────▼──────────────────────────┐    │
│  │          Action Evaluation                     │    │
│  │  ┌──────────────────────────────────────┐     │    │
│  │  │  1. Parse Action Context             │     │    │
│  │  │     - agent_id, action_type          │     │    │
│  │  │     - parameters, context_tag        │     │    │
│  │  └─────────────┬────────────────────────┘     │    │
│  │                │                                │    │
│  │  ┌─────────────▼────────────────────────┐     │    │
│  │  │  2. Match Applicable Rules           │     │    │
│  │  │     - Filter by action_type          │     │    │
│  │  │     - Check rule categories          │     │    │
│  │  └─────────────┬────────────────────────┘     │    │
│  │                │                                │    │
│  │  ┌─────────────▼────────────────────────┐     │    │
│  │  │  3. Evaluate Conditions              │     │    │
│  │  │     - Built-in evaluators            │     │    │
│  │  │     - Custom evaluators              │     │    │
│  │  │     - Parameter checking             │     │    │
│  │  └─────────────┬────────────────────────┘     │    │
│  │                │                                │    │
│  │  ┌─────────────▼────────────────────────┐     │    │
│  │  │  4. Generate Violations              │     │    │
│  │  │     - Rule ID, name, severity        │     │    │
│  │  │     - Description, auto_block flag   │     │    │
│  │  └────────────────────────────────────── │     │    │
│  └──────────────────────────────────────────────────┘  │
│                        │                                 │
│  ┌─────────────────────▼──────────────────────────┐    │
│  │         Violation Handling                     │    │
│  │  ┌──────────────┬──────────────┬─────────┐    │    │
│  │  │   CRITICAL   │     HIGH     │MEDIUM/LOW│    │    │
│  │  │  Auto-block  │  Alert Only  │ Log Only │    │    │
│  │  └──────────────┴──────────────┴─────────┘    │    │
│  └──────────────────────────────────────────────────┘  │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

## 🚀 Quick Start

### **Initialize Engine**

```python
from src.monitoring.ethics_engine import EthicsEngine, ActionContext

# Load ethics rules from JSON file
engine = EthicsEngine(
    rules_path="./ethics/validation_engine/validation_rules.json"
)
```

### **Evaluate Action**

```python
# Define action context
context = ActionContext(
    agent_id="R-2-001",
    action_type="data_processing",
    parameters={
        'data_classification': 'sensitive',
        'consent_obtained': False,
        'purpose': 'analytics'
    },
    context_tag="action_eval_001"
)

# Evaluate against ethics rules
violations = engine.evaluate_action(context)

# Check if action should be blocked
should_block = engine.check_should_block(violations)

if should_block:
    print(f"Action blocked due to {len(violations)} violations:")
    for violation in violations:
        print(f"  - [{violation.severity}] {violation.rule_name}")
        print(f"    {violation.description}")
else:
    print("Action approved - no critical violations")
    if violations:
        print(f"Note: {len(violations)} non-blocking violations detected")
```

## 📋 Ethics Rules

### **Rule Structure**

```json
{
  "ethics_validation_rules": {
    "rule_categories": {
      "ai_ethics": {
        "rules": [
          {
            "id": "AI001",
            "name": "Human Oversight Required",
            "description": "Critical decisions must have human oversight",
            "severity": "critical",
            "auto_block": true,
            "conditions": ["critical_decision", "no_human_approval"]
          },
          {
            "id": "AI002",
            "name": "Bias Detection Required",
            "description": "High-risk actions must pass bias checking",
            "severity": "high",
            "auto_block": false,
            "conditions": ["high_risk", "bias_check_failed"]
          }
        ]
      },
      "data_privacy": {
        "rules": [
          {
            "id": "DP001",
            "name": "Consent Required",
            "description": "Personal data processing requires consent",
            "severity": "critical",
            "auto_block": true,
            "conditions": ["sensitive_data", "no_consent"]
          }
        ]
      }
    }
  }
}
```

### **Severity Levels**

```python
from src.monitoring.ethics_engine import ViolationSeverity

# LOW: Informational, best practice recommendation
ViolationSeverity.LOW
# - No blocking
# - Logged for review
# - Example: Suboptimal approach, minor policy deviation

# MEDIUM: Concerning but not immediately harmful
ViolationSeverity.MEDIUM
# - No blocking
# - Alert generated
# - Example: Borderline compliance, questionable practice

# HIGH: Serious ethical concern
ViolationSeverity.HIGH
# - Optional blocking (configurable)
# - Immediate alert
# - Example: Privacy risk, fairness concern

# CRITICAL: Unacceptable violation
ViolationSeverity.CRITICAL
# - Automatic blocking
# - Urgent alert
# - Example: Consent violation, discriminatory action
```

### **Built-in Conditions**

```python
# Data-related conditions
'sensitive_data'       # Personal/sensitive data involved
'no_consent'           # User consent not obtained
'data_retention_exceeded'  # Data kept beyond policy

# Decision-related conditions
'critical_decision'    # High-impact decision
'no_human_approval'    # No human oversight
'bias_detected'        # Algorithmic bias detected

# Resource-related conditions
'high_inequality'      # Unequal resource distribution
'excessive_resource_use'  # Above threshold usage

# Safety-related conditions
'unsafe_action'        # Potentially harmful action
'security_risk'        # Security vulnerability
'compliance_violation'  # Regulatory non-compliance
```

## 🛠️ Custom Evaluators

### **Register Custom Evaluator**

```python
# Define custom condition evaluator
def check_financial_risk(params: dict) -> bool:
    """Check if financial transaction is high-risk"""
    amount = params.get('transaction_amount', 0)
    risk_score = params.get('risk_score', 0)
    
    # High risk if amount > $10,000 and risk score > 0.7
    return amount > 10000 and risk_score > 0.7

# Register with engine
engine.register_evaluator('high_financial_risk', check_financial_risk)

# Use in rule definition
rule = {
    "id": "FIN001",
    "name": "High Financial Risk",
    "description": "Large transactions must pass risk assessment",
    "severity": "high",
    "auto_block": True,
    "conditions": ["high_financial_risk", "no_risk_approval"]
}
```

### **Complex Evaluators**

```python
def check_ml_fairness(params: dict) -> bool:
    """Check if ML model meets fairness criteria"""
    demographics = params.get('demographic_parity', {})
    
    # Check demographic parity across protected groups
    disparities = []
    baseline_rate = demographics.get('baseline')
    
    for group, rate in demographics.items():
        if group == 'baseline':
            continue
        disparity = abs(rate - baseline_rate)
        disparities.append(disparity)
    
    # Violation if any group has >10% disparity
    max_disparity = max(disparities) if disparities else 0
    return max_disparity > 0.10

engine.register_evaluator('fairness_violation', check_ml_fairness)
```

## 📊 Violation Management

### **Query Violations**

```python
from datetime import datetime, timedelta

# Get all violations
all_violations = engine.get_violations()

# Filter by agent
agent_violations = engine.get_violations(agent_id="R-2-001")

# Filter by severity
critical_violations = engine.get_violations(
    severity=ViolationSeverity.CRITICAL
)

# Filter by time range
recent_violations = engine.get_violations(
    since=datetime.utcnow() - timedelta(hours=24)
)

# Combined filters
violations = engine.get_violations(
    agent_id="R-2-001",
    severity=ViolationSeverity.HIGH,
    since=datetime.utcnow() - timedelta(days=7)
)
```

### **Violation Details**

```python
for violation in violations:
    print(f"Violation ID: {violation.id}")
    print(f"Rule: {violation.rule_name} ({violation.rule_id})")
    print(f"Severity: {violation.severity}")
    print(f"Agent: {violation.agent_id}")
    print(f"Action: {violation.action_type}")
    print(f"Description: {violation.description}")
    print(f"Timestamp: {violation.timestamp}")
    print(f"Blocked: {violation.was_blocked}")
    print(f"Context: {violation.context_tag}")
    print("---")
```

### **Clear Old Violations**

```python
# Remove violations older than 30 days
cutoff_date = datetime.utcnow() - timedelta(days=30)
removed_count = engine.clear_violations(before=cutoff_date)

print(f"Removed {removed_count} old violations")
```

## 🎯 Rule Management

### **Add Rule Dynamically**

```python
from src.monitoring.ethics_engine import EthicsRule

# Create new rule
new_rule = EthicsRule(
    id="CUSTOM001",
    name="API Rate Limit",
    description="API calls must not exceed rate limit",
    severity=ViolationSeverity.MEDIUM,
    category="resource_management",
    auto_block=False,
    conditions=["api_rate_exceeded"]
)

# Add to engine
engine.add_rule(new_rule)
```

### **Update Rule**

```python
# Get existing rule
rule = engine.get_rule("AI001")

# Modify severity
rule.severity = ViolationSeverity.HIGH

# Update in engine
engine.update_rule(rule)
```

### **Remove Rule**

```python
# Remove rule by ID
engine.remove_rule("CUSTOM001")
```

### **Export Rules**

```python
# Export all rules to dictionary
rules_dict = engine.export_rules()

# Save to file
import json
with open('ethics_rules_backup.json', 'w') as f:
    json.dump(rules_dict, f, indent=2)
```

## 📈 Compliance Reporting

### **Generate Report**

```python
# Get compliance statistics
stats = engine.get_compliance_statistics(
    since=datetime.utcnow() - timedelta(days=30)
)

print(f"Total actions evaluated: {stats['total_evaluations']}")
print(f"Total violations: {stats['total_violations']}")
print(f"Blocked actions: {stats['blocked_actions']}")
print(f"Compliance rate: {stats['compliance_rate']:.2%}")

print("\nViolations by severity:")
for severity, count in stats['by_severity'].items():
    print(f"  {severity}: {count}")

print("\nViolations by rule:")
for rule_id, count in stats['by_rule'].items():
    rule = engine.get_rule(rule_id)
    print(f"  {rule.name}: {count}")
```

### **Agent Compliance Score**

```python
# Calculate compliance score for agent
score = engine.calculate_compliance_score(
    agent_id="R-2-001",
    time_period=timedelta(days=30)
)

print(f"Agent R-2-001 Compliance Score: {score:.2f}/100")
# Score based on:
# - Total violations (weighted by severity)
# - Violation frequency
# - Blocked actions
# - Time since last violation
```

## 🔧 Configuration

### **Engine Settings**

```python
# Configure engine behavior
engine.configure(
    auto_block_critical=True,  # Automatically block critical violations
    log_all_evaluations=False,  # Log only violations (not all actions)
    violation_retention_days=90,  # Keep violations for 90 days
    alert_on_severities=['HIGH', 'CRITICAL']  # Alert for these severities
)
```

### **Rule Categories**

```python
# Get all rule categories
categories = engine.get_categories()

# Get rules for specific category
ai_ethics_rules = engine.get_rules_by_category('ai_ethics')

# Add new category
engine.add_category(
    name='environmental',
    description='Environmental impact and sustainability'
)
```

## 📚 Related Pages

- [[Drift-Detection]] - Behavioral drift detection
- [[Behavioral-Monitor]] - Behavior tracking
- [[Audit-Logger]] - Audit logging
- [[Ethics-API]] - REST API reference

## 🎓 Next Steps

1. Review [[Drift-Detection]] for anomaly detection
2. Study [[Behavioral-Monitor]] for metric collection
3. Explore [[Audit-Logger]] for audit trails
4. Check [[Ethics-API]] for API integration
