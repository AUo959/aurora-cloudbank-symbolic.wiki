# Quantum Simulator

Aurora's quantum simulator provides **local quantum circuit simulation** with support for multiple backends (Qiskit, Cirq, Pennylane) and seamless integration with cloud quantum hardware.

## 🌌 Overview

```
┌─────────────────────────────────────────────────────────────┐
│                Application Layer                             │
│  Agents • Workflows • Decision Systems                      │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│          Quantum Orchestrator                                │
│  • Backend Selection  • Circuit Optimization                │
│  • Cache Management  • Error Mitigation                     │
└──────┬──────────────┬───────────────────┬──────────────────┘
       │              │                   │
  ┌────▼───┐    ┌────▼────┐        ┌────▼─────┐
  │Qiskit  │    │  Cirq   │        │Pennylane │
  │Backend │    │ Backend │        │ Backend  │
  └────┬───┘    └────┬────┘        └────┬─────┘
       │             │                   │
       └─────────────┴───────────────────┘
                     │
        ┌────────────▼──────────────┐
        │  Local Simulation Engine  │
        │  StateVector • Density    │
        │  Matrix • Stabilizer      │
        └───────────────────────────┘
```

## 🚀 Quick Start

### **Basic Simulation**

```python
from modules.quantum_simulator import (
    QuantumOrchestrator,
    QuantumBackend,
    get_orchestrator
)

# Initialize orchestrator
orchestrator = get_orchestrator()
await orchestrator.initialize_cache()

# Create simple quantum circuit
circuit_spec = {
    "num_qubits": 2,
    "gates": [
        {"type": "H", "target": 0},
        {"type": "CNOT", "control": 0, "target": 1}
    ],
    "measure": [0, 1]
}

# Run simulation
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit_spec,
    backend=QuantumBackend.QISKIT_LOCAL,
    shots=1000,
    context_tag="bell_state_sim"
)

print(f"Results: {result.counts}")
# Output: {'00': 503, '11': 497}
```

### **Advanced Scenario**

```python
from modules.quantum_simulator import ScenarioEngine, ScenarioType

engine = ScenarioEngine(orchestrator)

# Run supply chain optimization
result = await engine.run_scenario(
    scenario_type=ScenarioType.SUPPLY_CHAIN,
    parameters={
        "num_locations": 5,
        "demand_pattern": "seasonal",
        "optimize_for": "cost"
    },
    context_tag="supply_chain_q4"
)

print(f"Optimal route: {result.optimal_solution}")
print(f"Cost reduction: {result.metrics['cost_reduction']:.1%}")
```

## 🎛️ Quantum Orchestrator

### **Initialization**

```python
from modules.quantum_simulator import QuantumOrchestrator

orchestrator = QuantumOrchestrator(
    default_backend=QuantumBackend.QISKIT_LOCAL,
    cache_enabled=True,
    max_qubits=20,
    error_mitigation=True
)

# Initialize cache (required before first simulation)
await orchestrator.initialize_cache()

# Check available backends
backends = orchestrator.list_available_backends()
print(f"Available backends: {backends}")
```

### **Backend Selection**

| Backend | Max Qubits | Speed | Use Case |
|---------|-----------|-------|----------|
| `QISKIT_LOCAL` | 20 | Fast | Development, testing |
| `CIRQ_LOCAL` | 25 | Fast | Google-specific algorithms |
| `PENNYLANE_LOCAL` | 15 | Medium | Quantum ML integration |
| `AWS_BRAKET_SV1` | 34 | Slow | Large-scale simulation |
| `IBM_QUANTUM` | 127 | Slowest | Real hardware access |

```python
# Automatic backend selection based on circuit size
circuit = {...}  # 15-qubit circuit
backend = orchestrator.select_optimal_backend(circuit)
print(f"Selected: {backend}")  # QISKIT_LOCAL

# Manual backend specification
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    backend=QuantumBackend.CIRQ_LOCAL,
    shots=1000
)
```

## 🔧 Circuit Specification

### **Circuit Format**

Aurora uses a **backend-agnostic circuit specification** format:

```python
circuit_spec = {
    "num_qubits": 3,
    "gates": [
        # Single-qubit gates
        {"type": "H", "target": 0},
        {"type": "X", "target": 1},
        {"type": "Y", "target": 2},
        {"type": "Z", "target": 0},
        {"type": "S", "target": 1},
        {"type": "T", "target": 2},
        
        # Rotation gates
        {"type": "RX", "target": 0, "angle": 1.57},  # π/2
        {"type": "RY", "target": 1, "angle": 3.14},  # π
        {"type": "RZ", "target": 2, "angle": 0.785},  # π/4
        
        # Multi-qubit gates
        {"type": "CNOT", "control": 0, "target": 1},
        {"type": "CZ", "control": 1, "target": 2},
        {"type": "SWAP", "targets": [0, 2]},
        
        # Toffoli (3-qubit)
        {"type": "TOFFOLI", "controls": [0, 1], "target": 2}
    ],
    "measure": [0, 1, 2],  # Measure all qubits
    "measure_basis": "Z"   # Optional: X, Y, or Z basis
}
```

### **Supported Gates**

**Single-Qubit Gates:**
- `H` - Hadamard
- `X`, `Y`, `Z` - Pauli gates
- `S`, `T` - Phase gates
- `RX`, `RY`, `RZ` - Rotation gates (require `angle` parameter)
- `U` - Universal gate (requires `theta`, `phi`, `lambda`)

**Two-Qubit Gates:**
- `CNOT`, `CX` - Controlled-NOT
- `CZ` - Controlled-Z
- `SWAP` - Swap qubits
- `iSWAP` - Imaginary swap

**Three-Qubit Gates:**
- `TOFFOLI`, `CCX` - Controlled-controlled-NOT
- `FREDKIN`, `CSWAP` - Controlled-SWAP

## 📊 Simulation Results

### **Result Format**

```python
from dataclasses import dataclass

@dataclass
class SimulationResult:
    counts: Dict[str, int]           # Measurement counts
    statevector: Optional[np.ndarray] # Final statevector
    execution_time_ms: float         # Simulation time
    backend_used: str                # Backend identifier
    shots: int                       # Number of shots
    metadata: Dict                   # Additional info
    dlp_seal: str                    # DLP hash for traceability

# Example result
result = await orchestrator.simulate_circuit(circuit_spec, shots=1000)

print(f"Counts: {result.counts}")
# {'000': 126, '001': 119, '010': 128, '011': 125,
#  '100': 127, '101': 123, '110': 124, '111': 128}

print(f"Execution time: {result.execution_time_ms:.2f}ms")
# 45.32ms

# Get probability distribution
probs = {
    state: count / result.shots
    for state, count in result.counts.items()
}
```

### **Statevector Analysis**

```python
# Request statevector in simulation
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    return_statevector=True,
    backend=QuantumBackend.QISKIT_LOCAL
)

# Analyze statevector
import numpy as np

sv = result.statevector
print(f"Statevector: {sv}")
# [0.707+0j, 0+0j, 0+0j, 0.707+0j]

# Calculate probabilities
probs = np.abs(sv) ** 2
print(f"Probabilities: {probs}")
# [0.5, 0.0, 0.0, 0.5]

# Verify normalization
assert np.isclose(np.sum(probs), 1.0)
```

## 🎯 Advanced Features

### **Circuit Caching**

```python
# Enable caching for identical circuits
orchestrator.cache_enabled = True

# First run - computed
result1 = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    shots=1000
)
print(f"Time: {result1.execution_time_ms:.2f}ms")  # 45ms

# Second run - cached
result2 = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    shots=1000
)
print(f"Time: {result2.execution_time_ms:.2f}ms")  # 2ms (cached)

# Clear cache
orchestrator.clear_cache()
```

### **Error Mitigation**

```python
# Enable error mitigation
orchestrator.error_mitigation = True

# Simulate with noise model
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    shots=1000,
    noise_model="depolarizing",
    noise_strength=0.01  # 1% error rate
)

# Apply Zero-Noise Extrapolation (ZNE)
mitigated_result = orchestrator.apply_zne(
    noisy_results=[result],
    scale_factors=[1.0, 1.5, 2.0]
)
```

### **Parametric Circuits**

```python
# Define parametric circuit
parametric_circuit = {
    "num_qubits": 2,
    "gates": [
        {"type": "RY", "target": 0, "angle": "theta"},
        {"type": "RY", "target": 1, "angle": "phi"},
        {"type": "CNOT", "control": 0, "target": 1}
    ],
    "measure": [0, 1]
}

# Bind parameters and simulate
import numpy as np

results = []
for theta in np.linspace(0, 2*np.pi, 10):
    circuit = orchestrator.bind_parameters(
        parametric_circuit,
        {"theta": theta, "phi": np.pi/4}
    )
    result = await orchestrator.simulate_circuit(circuit, shots=100)
    results.append(result)

# Analyze parameter sweep
for i, result in enumerate(results):
    print(f"θ={i*np.pi/5:.2f}: {result.counts}")
```

### **Batch Simulation**

```python
# Simulate multiple circuits in parallel
circuits = [circuit1, circuit2, circuit3]

results = await orchestrator.simulate_batch(
    circuits=circuits,
    shots=1000,
    backend=QuantumBackend.QISKIT_LOCAL,
    parallel=True
)

# Process results
for i, result in enumerate(results):
    print(f"Circuit {i}: {result.counts}")
```

## 🔬 Scenario Engine

### **Built-in Scenarios**

```python
from modules.quantum_simulator import ScenarioType

# Available scenario types
scenarios = [
    ScenarioType.SUPPLY_CHAIN,
    ScenarioType.ENERGY_GRID,
    ScenarioType.RISK_ANALYSIS,
    ScenarioType.PORTFOLIO_OPTIMIZATION,
    ScenarioType.QUANTUM_CHEMISTRY,
    ScenarioType.MACHINE_LEARNING
]
```

### **Supply Chain Optimization**

```python
result = await engine.run_scenario(
    scenario_type=ScenarioType.SUPPLY_CHAIN,
    parameters={
        "num_locations": 5,
        "num_products": 3,
        "demand_pattern": "seasonal",
        "optimize_for": "cost",
        "constraints": {
            "max_inventory": 1000,
            "min_service_level": 0.95
        }
    },
    context_tag="supply_chain_opt"
)

print(f"Optimal route: {result.optimal_solution}")
print(f"Total cost: ${result.metrics['total_cost']:,.2f}")
print(f"Service level: {result.metrics['service_level']:.1%}")
```

### **Energy Grid Simulation**

```python
result = await engine.run_scenario(
    scenario_type=ScenarioType.ENERGY_GRID,
    parameters={
        "num_nodes": 10,
        "generation_mix": {
            "solar": 0.3,
            "wind": 0.2,
            "hydro": 0.3,
            "nuclear": 0.2
        },
        "demand_profile": "residential",
        "time_horizon_hours": 24
    },
    context_tag="grid_sim_001"
)

print(f"Grid stability: {result.metrics['stability_score']:.2f}")
print(f"Renewable utilization: {result.metrics['renewable_utilization']:.1%}")
```

### **Custom Scenarios**

```python
# Define custom scenario
class CustomScenario:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator
    
    async def run(self, parameters):
        # Build quantum circuit for problem
        circuit = self._build_circuit(parameters)
        
        # Simulate
        result = await self.orchestrator.simulate_circuit(
            circuit_spec=circuit,
            shots=parameters.get("shots", 1000)
        )
        
        # Post-process
        solution = self._extract_solution(result)
        return solution

# Use custom scenario
scenario = CustomScenario(orchestrator)
result = await scenario.run({"problem_size": 10})
```

## 📈 Performance Optimization

### **Backend Performance Comparison**

```python
import time

backends = [
    QuantumBackend.QISKIT_LOCAL,
    QuantumBackend.CIRQ_LOCAL,
    QuantumBackend.PENNYLANE_LOCAL
]

for backend in backends:
    start = time.time()
    result = await orchestrator.simulate_circuit(
        circuit_spec=circuit,
        backend=backend,
        shots=1000
    )
    elapsed = time.time() - start
    print(f"{backend}: {elapsed*1000:.2f}ms")

# Output:
# QISKIT_LOCAL: 45.32ms
# CIRQ_LOCAL: 52.18ms
# PENNYLANE_LOCAL: 67.45ms
```

### **Memory Management**

```python
# Monitor memory usage
stats = orchestrator.get_memory_stats()
print(f"Cache size: {stats.cache_size_mb:.2f}MB")
print(f"Cached circuits: {stats.cached_circuits}")

# Clear cache if memory pressure
if stats.cache_size_mb > 1000:  # 1GB limit
    orchestrator.clear_cache()
```

### **Circuit Optimization**

```python
# Enable circuit optimization
orchestrator.optimize_circuits = True

# Optimization levels
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    optimization_level=3,  # 0=none, 1=light, 2=medium, 3=heavy
    shots=1000
)

# Compare gate counts
original_gates = len(circuit["gates"])
optimized_gates = result.metadata["optimized_gate_count"]
print(f"Gate reduction: {1 - optimized_gates/original_gates:.1%}")
```

## 🔍 Debugging & Visualization

### **Circuit Visualization**

```python
# Export circuit to Qiskit for visualization
qiskit_circuit = orchestrator.to_qiskit_circuit(circuit_spec)

# Draw circuit
from qiskit.visualization import circuit_drawer
circuit_drawer(qiskit_circuit, output='text')

# Output:
#      ┌───┐     
# q_0: ┤ H ├──■──
#      └───┘┌─┴─┐
# q_1: ─────┤ X ├
#           └───┘
```

### **Statevector Visualization**

```python
from qiskit.visualization import plot_state_city

# Get statevector
result = await orchestrator.simulate_circuit(
    circuit_spec=circuit,
    return_statevector=True
)

# Plot
plot_state_city(result.statevector)
```

### **Logging**

```python
import logging

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger("quantum_simulator")

# Simulate with logging
result = await orchestrator.simulate_circuit(circuit_spec, shots=1000)
# DEBUG: Backend selected: QISKIT_LOCAL
# DEBUG: Circuit compiled in 5.3ms
# DEBUG: Simulation completed in 45.2ms
```

## 📚 Related Pages

- [[Cloud-Backends]] - Cloud quantum hardware integration
- [[Quantum-Forge-v3]] - Advanced quantum workflows
- [[Entanglement-Networks]] - Quantum state management
- [[Quantum-API]] - REST API reference

## 🎓 Next Steps

1. Explore [[Cloud-Backends]] for AWS/Azure quantum hardware
2. Review [[Quantum-Forge-v3]] for production workflows
3. Check [[Quantum-API]] for HTTP endpoint usage
4. Study [[Testing]] for quantum simulation test patterns
