# Quantum API

Aurora's **Quantum API** provides REST endpoints for quantum circuit execution, scenario simulation, and hardware backend management. All quantum operations integrate with DLP tracking and support both local simulation and cloud hardware execution.

## 🌟 Overview

The Quantum API exposes **13 endpoints** for:

- **Circuit Execution**: Submit and run quantum circuits
- **Scenario Simulation**: Pre-configured quantum scenarios (supply chain, energy grid, risk analysis)
- **Backend Management**: List and configure quantum backends
- **Job Management**: Async job submission with polling
- **Health Monitoring**: System status and metrics

**Base Path**: `/quantum/*`

```
┌────────────────────────────────────────────────────────────┐
│                    FastAPI Server                          │
│                 (api/aurora_api.py)                        │
└────────────────────┬───────────────────────────────────────┘
                     │
┌────────────────────▼───────────────────────────────────────┐
│         Quantum Simulator Router                           │
│     (modules/quantum_simulator/api.py)                     │
└────────────────────┬───────────────────────────────────────┘
                     │
        ┌────────────┼────────────┬──────────────┐
        │            │            │              │
┌───────▼──────┐ ┌──▼────────┐ ┌▼──────────┐ ┌─▼──────────┐
│   Qiskit     │ │   Cirq    │ │ Pennylane │ │AWS Braket  │
│  Simulator   │ │ Simulator │ │ Simulator │ │ (Cloud)    │
└──────────────┘ └───────────┘ └───────────┘ └────────────┘
```

## 🚀 Quick Start

### **Basic Circuit Execution**

```python
import httpx

# Submit quantum circuit
circuit = {
    "qubits": 2,
    "gates": [
        {"type": "H", "target": 0},
        {"type": "CNOT", "control": 0, "target": 1}
    ],
    "measurements": [0, 1]
}

response = httpx.post(
    "http://localhost:8000/quantum/circuit",
    json={
        "circuit": circuit,
        "backend": "qiskit",
        "shots": 1024,
        "context_tag": "bell_state_test"
    }
)

result = response.json()
print(f"Counts: {result['counts']}")
print(f"Job ID: {result['job_id']}")
```

### **Run Scenario**

```python
# Execute pre-configured scenario
response = httpx.post(
    "http://localhost:8000/quantum/simulate",
    json={
        "scenario_type": "SUPPLY_CHAIN",
        "parameters": {
            "num_locations": 5,
            "num_items": 10,
            "optimization_rounds": 3
        },
        "backend": "qiskit",
        "context_tag": "supply_chain_opt"
    }
)

result = response.json()
print(f"Optimal Solution: {result['optimal_solution']}")
print(f"Cost: {result['total_cost']}")
```

## 📡 Endpoints

### **POST /quantum/simulate**

Execute quantum simulation scenario.

**Request Body**:
```json
{
  "scenario_type": "SUPPLY_CHAIN",
  "parameters": {
    "num_locations": 5,
    "num_items": 10,
    "optimization_rounds": 3
  },
  "backend": "qiskit",
  "shots": 1024,
  "context_tag": "scenario_001"
}
```

**Response**:
```json
{
  "success": true,
  "job_id": "job_abc123",
  "scenario_type": "SUPPLY_CHAIN",
  "optimal_solution": [0, 3, 1, 4, 2],
  "total_cost": 1547.23,
  "execution_time_ms": 2341,
  "backend": "qiskit",
  "dlp_export": {
    "context_tag": "scenario_001",
    "timestamp": "2025-11-16T10:30:00Z",
    "symbolic_hash": "sha256:abc..."
  }
}
```

**Scenario Types**:
- `SUPPLY_CHAIN`: Optimize logistics routing
- `ENERGY_GRID`: Power distribution optimization
- `RISK_ANALYSIS`: Financial risk assessment
- `PORTFOLIO_OPTIMIZATION`: Investment portfolio
- `NETWORK_FLOW`: Network traffic optimization

### **POST /quantum/circuit**

Execute custom quantum circuit.

**Request Body**:
```json
{
  "circuit": {
    "qubits": 3,
    "gates": [
      {"type": "H", "target": 0},
      {"type": "CNOT", "control": 0, "target": 1},
      {"type": "CNOT", "control": 1, "target": 2}
    ],
    "measurements": [0, 1, 2]
  },
  "backend": "qiskit",
  "shots": 2048,
  "optimization_level": 1,
  "context_tag": "ghz_state"
}
```

**Response**:
```json
{
  "success": true,
  "job_id": "job_def456",
  "counts": {
    "000": 1024,
    "111": 1024
  },
  "execution_time_ms": 156,
  "backend": "qiskit",
  "fidelity": 0.9987,
  "dlp_export": {
    "context_tag": "ghz_state",
    "timestamp": "2025-11-16T10:31:00Z"
  }
}
```

**Gate Types**:
- `H`: Hadamard
- `X`, `Y`, `Z`: Pauli gates
- `CNOT`: Controlled-NOT
- `CZ`: Controlled-Z
- `RX`, `RY`, `RZ`: Rotation gates (require `angle` parameter)
- `T`, `S`: Phase gates
- `SWAP`: Swap gate

### **GET /quantum/backends**

List available quantum backends.

**Response**:
```json
{
  "backends": [
    {
      "name": "qiskit",
      "type": "simulator",
      "max_qubits": 32,
      "available": true
    },
    {
      "name": "cirq",
      "type": "simulator",
      "max_qubits": 32,
      "available": true
    },
    {
      "name": "AWS_BRAKET_SV1",
      "type": "cloud_simulator",
      "max_qubits": 34,
      "available": true,
      "cost_per_shot": 0.00001
    },
    {
      "name": "IBM_QUANTUM_127Q",
      "type": "hardware",
      "max_qubits": 127,
      "available": true,
      "queue_depth": 45
    }
  ]
}
```

### **GET /quantum/scenarios**

List available scenario types.

**Response**:
```json
{
  "scenarios": [
    {
      "type": "SUPPLY_CHAIN",
      "description": "Optimize logistics routing and resource allocation",
      "required_parameters": ["num_locations", "num_items"],
      "optional_parameters": ["optimization_rounds", "max_distance"]
    },
    {
      "type": "ENERGY_GRID",
      "description": "Power distribution network optimization",
      "required_parameters": ["num_nodes", "total_power"],
      "optional_parameters": ["grid_topology", "loss_factor"]
    }
  ]
}
```

### **POST /quantum/job**

Submit asynchronous quantum job.

**Request Body**:
```json
{
  "circuit": { /* circuit specification */ },
  "backend": "AWS_BRAKET_IONQ",
  "shots": 1024,
  "async": true,
  "context_tag": "async_job_001"
}
```

**Response**:
```json
{
  "job_id": "job_ghi789",
  "status": "queued",
  "estimated_completion": "2025-11-16T11:00:00Z"
}
```

### **GET /quantum/job/{job_id}**

Get job status and results.

**Response** (Running):
```json
{
  "job_id": "job_ghi789",
  "status": "running",
  "progress": 0.45,
  "started_at": "2025-11-16T10:35:00Z"
}
```

**Response** (Completed):
```json
{
  "job_id": "job_ghi789",
  "status": "completed",
  "counts": { "000": 512, "111": 512 },
  "execution_time_ms": 5432,
  "completed_at": "2025-11-16T10:42:00Z"
}
```

### **DELETE /quantum/job/{job_id}**

Cancel running job.

**Response**:
```json
{
  "success": true,
  "job_id": "job_ghi789",
  "status": "cancelled"
}
```

### **GET /quantum/health**

System health check.

**Response**:
```json
{
  "status": "healthy",
  "available_backends": 4,
  "active_jobs": 12,
  "queue_depth": 3,
  "cache_size_mb": 45.2,
  "uptime_seconds": 86400
}
```

### **GET /quantum/metrics**

Detailed system metrics.

**Response**:
```json
{
  "total_jobs": 1547,
  "successful_jobs": 1532,
  "failed_jobs": 15,
  "average_execution_time_ms": 234,
  "p95_execution_time_ms": 890,
  "backends": {
    "qiskit": {
      "jobs": 1200,
      "success_rate": 0.995,
      "avg_execution_ms": 150
    },
    "AWS_BRAKET_SV1": {
      "jobs": 347,
      "success_rate": 0.988,
      "avg_execution_ms": 450
    }
  }
}
```

## 🛠️ Using Python SDK

### **Installation**

```bash
pip install aurora-cloudbank-sdk
```

### **SDK Examples**

```python
from aurora_sdk import AuroraClient

# Initialize client
client = AuroraClient(base_url="http://localhost:8000")

# Run scenario
result = await client.quantum.run_scenario(
    scenario_type="SUPPLY_CHAIN",
    parameters={"num_locations": 5, "num_items": 10},
    backend="qiskit",
    context_tag="sdk_test"
)

print(f"Optimal solution: {result.optimal_solution}")

# Execute circuit
circuit = client.quantum.create_circuit(qubits=2)
circuit.add_gate("H", target=0)
circuit.add_gate("CNOT", control=0, target=1)

result = await client.quantum.execute(circuit, shots=1024)
print(f"Counts: {result.counts}")

# List backends
backends = await client.quantum.list_backends()
for backend in backends:
    print(f"{backend.name}: {backend.max_qubits} qubits")
```

## 📊 Error Handling

### **Error Response Format**

```json
{
  "success": false,
  "error": {
    "code": "BACKEND_UNAVAILABLE",
    "message": "Backend 'AWS_BRAKET_IONQ' is currently unavailable",
    "details": {
      "backend": "AWS_BRAKET_IONQ",
      "reason": "Queue full",
      "retry_after": 300
    }
  }
}
```

### **Error Codes**

| Code | Description |
|------|-------------|
| `INVALID_CIRCUIT` | Circuit specification invalid |
| `BACKEND_UNAVAILABLE` | Requested backend not available |
| `INSUFFICIENT_QUBITS` | Backend doesn't support qubit count |
| `JOB_NOT_FOUND` | Job ID not found |
| `EXECUTION_FAILED` | Circuit execution failed |
| `TIMEOUT` | Job execution timeout |
| `RATE_LIMIT_EXCEEDED` | Too many requests |

## 🔐 Authentication

### **API Key Authentication**

```python
import httpx

headers = {
    "Authorization": "Bearer YOUR_API_KEY"
}

response = httpx.post(
    "http://localhost:8000/quantum/simulate",
    headers=headers,
    json={ /* request body */ }
)
```

### **Rate Limiting**

- **Limit**: 100 requests/minute per API key
- **Burst**: 10 simultaneous requests
- **Headers**:
  - `X-RateLimit-Limit`: Total limit
  - `X-RateLimit-Remaining`: Remaining requests
  - `X-RateLimit-Reset`: Reset timestamp

## 📚 Related Pages

- [[Quantum-Simulator]] - Local simulation details
- [[Cloud-Backends]] - Cloud hardware integration
- [[Quantum-Forge-v3]] - Advanced quantum workflows
- [[API-Catalog]] - Complete API reference

## 🎓 Next Steps

1. Review [[Quantum-Simulator]] for circuit basics
2. Explore [[Cloud-Backends]] for hardware options
3. Study [[Quantum-Forge-v3]] for advanced features
4. Check [[API-Catalog]] for all endpoints
