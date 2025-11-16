# Cloud Backends

Aurora integrates with **major cloud quantum computing providers** (AWS Braket, Azure Quantum, IBM Quantum, Google Quantum AI) for real quantum hardware access and large-scale simulations.

## 🌐 Supported Providers

| Provider | Simulators | Real Hardware | Max Qubits | Pricing |
|----------|-----------|---------------|------------|---------|
| **AWS Braket** | SV1, TN1, DM1 | IonQ, Rigetti, OQC | 34 (SV1) | $0.30-$4.50/task |
| **Azure Quantum** | Full state, Resource estimation | IonQ, Quantinuum, Rigetti | 29 (IonQ) | Credits-based |
| **IBM Quantum** | Qasm, Statevector | IBM Q (127q) | 127 | Free tier + paid |
| **Google Quantum AI** | Cirq simulator | Sycamore (53q) | 53 | Research access |

## 🚀 AWS Braket Integration

### **Setup**

```python
import boto3
from modules.quantum_simulator import CloudBackend, QuantumOrchestrator

# Configure AWS credentials
orchestrator = QuantumOrchestrator()
orchestrator.configure_aws(
    aws_access_key_id="YOUR_ACCESS_KEY",
    aws_secret_access_key="YOUR_SECRET_KEY",
    region="us-east-1",
    s3_bucket="my-braket-results"
)
```

### **Simulators**

**SV1 (State Vector Simulator)**
```python
# 34-qubit state vector simulator
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    backend=CloudBackend.AWS_BRAKET_SV1,
    shots=1000,
    context_tag="aws_sv1_sim"
)
```

**TN1 (Tensor Network Simulator)**
```python
# Large-scale tensor network simulator (50+ qubits)
result = await orchestrator.simulate_circuit(
    circuit_spec=large_circuit,
    backend=CloudBackend.AWS_BRAKET_TN1,
    shots=100,  # More expensive
    context_tag="aws_tn1_sim"
)
```

**DM1 (Density Matrix Simulator)**
```python
# Noise simulation with density matrices
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    backend=CloudBackend.AWS_BRAKET_DM1,
    noise_model="depolarizing",
    shots=1000
)
```

### **Real Hardware - IonQ**

```python
# IonQ Harmony (11 qubits)
result = await orchestrator.run_on_hardware(
    circuit_spec=circuit,
    backend=CloudBackend.AWS_BRAKET_IONQ,
    shots=1000,
    priority="normal",  # or "urgent"
    context_tag="ionq_hardware_001"
)

# Poll for results (async job)
job_id = result.job_id
while not orchestrator.is_job_complete(job_id):
    await asyncio.sleep(10)

final_result = await orchestrator.get_job_result(job_id)
```

## ☁️ Azure Quantum Integration

### **Setup**

```python
from azure.quantum import Workspace

# Configure Azure Quantum workspace
workspace = Workspace(
    subscription_id="YOUR_SUBSCRIPTION_ID",
    resource_group="quantum-rg",
    workspace_name="aurora-quantum",
    location="eastus"
)

orchestrator.configure_azure(workspace)
```

### **IonQ on Azure**

```python
result = await orchestrator.run_on_hardware(
    circuit_spec=circuit,
    backend=CloudBackend.AZURE_IONQ,
    shots=1000,
    context_tag="azure_ionq_001"
)
```

### **Quantinuum (Honeywell)**

```python
# High-fidelity trapped-ion quantum computer
result = await orchestrator.run_on_hardware(
    circuit_spec=circuit,
    backend=CloudBackend.AZURE_QUANTINUUM,
    shots=500,  # More expensive
    context_tag="quantinuum_001"
)
```

### **Resource Estimation**

```python
# Estimate resources for large-scale quantum algorithm
estimation = await orchestrator.estimate_resources(
    circuit_spec=shor_circuit,
    backend=CloudBackend.AZURE_RESOURCE_ESTIMATOR
)

print(f"Physical qubits: {estimation.physical_qubits}")
print(f"Runtime: {estimation.runtime_seconds}s")
print(f"T-gates: {estimation.t_gates}")
```

## 🔵 IBM Quantum Integration

### **Setup**

```python
from qiskit import IBMQ

# Load IBM Quantum account
IBMQ.save_account("YOUR_IBM_TOKEN")
IBMQ.load_account()

orchestrator.configure_ibm(provider=IBMQ.get_provider())
```

### **IBM Quantum Simulators**

```python
# QASM simulator (local IBM simulator)
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    backend=CloudBackend.IBM_QASM_SIMULATOR,
    shots=1000
)

# Statevector simulator
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    backend=CloudBackend.IBM_STATEVECTOR_SIMULATOR,
    return_statevector=True
)
```

### **IBM Real Hardware**

```python
# List available IBM hardware
backends = orchestrator.list_ibm_backends(
    operational=True,
    min_qubits=5
)

print(f"Available: {backends}")
# ['ibm_kyoto', 'ibm_osaka', 'ibm_brisbane']

# Run on real hardware
result = await orchestrator.run_on_hardware(
    circuit_spec=circuit,
    backend="ibm_kyoto",  # 127 qubits
    shots=1000,
    optimization_level=3,
    context_tag="ibm_hardware_001"
)
```

## 🟢 Google Quantum AI

### **Setup**

```python
import cirq
from cirq.google import Engine

# Configure Google Cloud credentials
engine = Engine(project_id="YOUR_PROJECT_ID")
orchestrator.configure_google(engine)
```

### **Cirq Simulator**

```python
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    backend=CloudBackend.GOOGLE_CIRQ_SIMULATOR,
    shots=1000
)
```

### **Sycamore Processor**

```python
# Access to Google's 53-qubit Sycamore processor
result = await orchestrator.run_on_hardware(
    circuit_spec=circuit,
    backend=CloudBackend.GOOGLE_SYCAMORE,
    shots=1000,
    context_tag="sycamore_001"
)
```

## 💰 Cost Management

### **Cost Estimation**

```python
# Estimate cost before running
cost_estimate = orchestrator.estimate_cost(
    circuit_spec=circuit,
    backend=CloudBackend.AWS_BRAKET_IONQ,
    shots=1000
)

print(f"Estimated cost: ${cost_estimate.total_usd:.2f}")
print(f"Task cost: ${cost_estimate.task_cost:.2f}")
print(f"Shot cost: ${cost_estimate.shot_cost:.2f}")

# Approve if acceptable
if cost_estimate.total_usd < 10.00:
    result = await orchestrator.run_on_hardware(...)
```

### **Budget Limits**

```python
# Set daily budget limit
orchestrator.set_budget_limit(
    daily_usd=50.00,
    alert_threshold=0.80  # Alert at 80%
)

# Check budget status
budget_status = orchestrator.get_budget_status()
print(f"Spent today: ${budget_status.spent_today:.2f}")
print(f"Remaining: ${budget_status.remaining:.2f}")
```

### **Cost Tracking**

```python
# Get cost breakdown
costs = orchestrator.get_cost_breakdown(
    start_date="2025-11-01",
    end_date="2025-11-16"
)

for provider, amount in costs.items():
    print(f"{provider}: ${amount:.2f}")

# Output:
# AWS_BRAKET: $125.40
# AZURE_QUANTUM: $87.20
# IBM_QUANTUM: $0.00 (free tier)
```

## 🔄 Job Management

### **Async Job Submission**

```python
# Submit job to cloud backend
job = await orchestrator.submit_job(
    circuit_spec=circuit,
    backend=CloudBackend.AWS_BRAKET_IONQ,
    shots=1000,
    priority="normal"
)

print(f"Job ID: {job.id}")
print(f"Status: {job.status}")  # 'QUEUED'
```

### **Job Monitoring**

```python
# Poll job status
while True:
    status = await orchestrator.get_job_status(job.id)
    print(f"Status: {status.state}")
    
    if status.state == "COMPLETED":
        result = await orchestrator.get_job_result(job.id)
        break
    elif status.state == "FAILED":
        print(f"Error: {status.error_message}")
        break
    
    await asyncio.sleep(30)  # Check every 30s
```

### **Batch Job Submission**

```python
# Submit multiple jobs in parallel
circuits = [circuit1, circuit2, circuit3]

jobs = await orchestrator.submit_batch(
    circuits=circuits,
    backend=CloudBackend.IBM_QASM_SIMULATOR,
    shots=1000
)

# Wait for all jobs
results = await orchestrator.wait_for_batch(jobs)
```

### **Job Cancellation**

```python
# Cancel running job
await orchestrator.cancel_job(job.id)

# Cancel all jobs for backend
await orchestrator.cancel_all_jobs(
    backend=CloudBackend.AWS_BRAKET_IONQ
)
```

## 📊 Provider Comparison

### **Performance Benchmark**

```python
import time

backends = [
    CloudBackend.AWS_BRAKET_SV1,
    CloudBackend.AZURE_IONQ,
    CloudBackend.IBM_QASM_SIMULATOR
]

for backend in backends:
    start = time.time()
    result = await orchestrator.simulate_circuit(
        circuit_spec=circuit,
        backend=backend,
        shots=1000
    )
    elapsed = time.time() - start
    
    print(f"{backend}:")
    print(f"  Time: {elapsed:.2f}s")
    print(f"  Cost: ${result.metadata.get('cost', 0):.2f}")
```

### **Fidelity Comparison**

```python
# Run same circuit on multiple backends
results = {}

for backend in [CloudBackend.AWS_BRAKET_IONQ, CloudBackend.AZURE_IONQ]:
    result = await orchestrator.run_on_hardware(
        circuit_spec=bell_state_circuit,
        backend=backend,
        shots=1000
    )
    results[backend] = result

# Calculate fidelity to ideal Bell state
ideal = {'00': 0.5, '11': 0.5}

for backend, result in results.items():
    observed = {k: v/1000 for k, v in result.counts.items()}
    fidelity = calculate_fidelity(ideal, observed)
    print(f"{backend} fidelity: {fidelity:.3f}")
```

## 🛡️ Error Mitigation

### **Readout Error Mitigation**

```python
# Calibrate readout errors
calibration = await orchestrator.calibrate_readout_errors(
    backend=CloudBackend.IBM_KYOTO,
    num_calibration_circuits=10
)

# Apply mitigation
result = await orchestrator.run_on_hardware(
    circuit_spec=circuit,
    backend=CloudBackend.IBM_KYOTO,
    shots=1000,
    error_mitigation=calibration
)
```

### **Zero-Noise Extrapolation (ZNE)**

```python
# Run circuit at multiple noise levels
scale_factors = [1.0, 1.5, 2.0, 2.5]
results = []

for scale in scale_factors:
    result = await orchestrator.run_on_hardware(
        circuit_spec=circuit,
        backend=CloudBackend.AWS_BRAKET_IONQ,
        shots=1000,
        noise_scale=scale
    )
    results.append(result)

# Extrapolate to zero noise
mitigated = orchestrator.apply_zne(results, scale_factors)
```

## 📚 Related Pages

- [[Quantum-Simulator]] - Local simulation
- [[Quantum-Forge-v3]] - Advanced workflows
- [[Quantum-API]] - REST API reference
- [[Cost-Analytics]] - Cost tracking and optimization

## 🎓 Next Steps

1. Set up cloud provider credentials
2. Start with free tier simulators
3. Estimate costs before hardware runs
4. Review [[Quantum-API]] for HTTP access
