# Data Flow

Detailed request/response patterns and data transformations in Aurora CloudBank Symbolic.

## 🔄 Core Data Flow Patterns

### 1. Memory Storage Flow

**Complete journey from client request to persistent storage:**

```
Client → API → Router → Manager → Storage → DLP → Response
```

**Detailed Steps:**

1. **Client Request** (POST /memory/create)
```json
{
  "content": {"user_query": "What is quantum entanglement?"},
  "memory_type": "AGENT",
  "importance": 8.5,
  "quantum_properties": {
    "magnitude": 1.5,
    "phase": 0.785
  }
}
```

2. **FastAPI Gateway Processing**
   - Rate limit check (per-IP): ✓
   - CSRF token validation: ✓
   - Auth token verification: ✓
   - Request schema validation: ✓

3. **Memory Router** (`modules/aumemmanager/api_integration.py`)
   - Parse request body
   - Create DLP context tag: `MEM-{timestamp}-{hash}`
   - Validate quantum properties range
   - Check capacity limits

4. **Hierarchical Memory Manager**
```python
# Vector encoding (10K dimensions)
vector = encode_content(content, dimensions=10000)

# Quantum properties calculation
magnitude = calculate_magnitude(importance, content_length)
phase = normalize_phase(provided_phase)
entanglement = compute_entanglement_score(context)

# Cultural scoring (CASK)
cultural_score = cask.score(content, context)

# Tier assignment
tier = assign_tier(importance, recency, access_frequency)
# active (importance > 7.0)
# working (5.0 < importance <= 7.0)
# archived (importance <= 5.0)
```

5. **Storage Backend**
   - **Active Tier**: In-memory cache (sub-ms access)
   - **Working Tier**: Compressed JSON (< 10ms access)
   - **Archived Tier**: Persistent storage (< 100ms access)

6. **DLP Export**
```python
manifest = {
    "export_id": "MEM-20251116-abc123",
    "timestamp": "2025-11-16T03:30:00Z",
    "context_tag": "memory_create_001",
    "data_hash": "sha256:...",
    "anchor_state": {
        "t1": 42,
        "srb": 1337
    },
    "lineage": ["client_request", "router", "manager", "storage"]
}
```

7. **Response Generation**
```json
{
  "memory_id": "mem_001",
  "tier": "active",
  "vector_dimensions": 10000,
  "quantum_state": {
    "magnitude": 1.5,
    "phase": 0.785,
    "entanglement": 0.42
  },
  "retrieval_hints": {
    "access_pattern": "frequent",
    "compression": false,
    "cache_ttl": 3600
  }
}
```

### 2. Quantum Simulation Flow

**End-to-end quantum algorithm execution:**

```
Request → Validation → Orchestrator → Backend → Results → Cache → Response
```

**Detailed Steps:**

1. **Quantum Request** (POST /quantum/simulate)
```json
{
  "scenario_type": "QAOA",
  "parameters": {
    "num_qubits": 4,
    "layers": 2,
    "problem": "max_cut",
    "graph": [[0,1], [1,2], [2,3], [3,0]]
  },
  "backend": "local"  # or "aws", "azure", "ibm", "google"
}
```

2. **Quantum Router Validation**
   - Scenario type validation (QAOA, VQE, chemistry, optimization)
   - Parameter range checks
   - Backend availability
   - Cache lookup (SHA256 of parameters)

3. **Quantum Orchestrator**
```python
# Initialize cache
initialize_cache()

# Select backend
if backend == "local":
    executor = QiskitSimulator()
elif backend == "aws":
    executor = AWSBraketBackend(credentials)
elif backend == "azure":
    executor = AzureQuantumBackend(workspace_id)
# ... etc

# Build circuit
circuit = build_qaoa_circuit(
    num_qubits=4,
    layers=2,
    problem_graph=graph
)
```

4. **Backend Execution**

**Local Simulation:**
```python
# Qiskit/Cirq local simulation
backend = Aer.get_backend('qasm_simulator')
job = execute(circuit, backend, shots=1000)
result = job.result()
counts = result.get_counts()
# Execution time: 1-5 seconds
```

**Cloud Backend (e.g., AWS Braket):**
```python
# Submit to AWS Braket
device = AwsDevice("arn:aws:braket:::device/quantum-simulator/amazon/sv1")
task = device.run(circuit, shots=1000)

# Poll for completion (async)
while task.state() != "COMPLETED":
    time.sleep(5)  # Check every 5 seconds

result = task.result()
counts = result.measurement_counts
# Execution time: 5-30 seconds
```

5. **Result Processing**
```python
# Parse quantum measurements
measurements = parse_counts(counts)

# Calculate statistics
statistics = {
    "mean_energy": calculate_mean_energy(measurements),
    "variance": calculate_variance(measurements),
    "success_probability": calculate_success_prob(measurements),
    "optimal_state": find_optimal_state(measurements)
}

# Store in cache with 24h TTL
cache.set(
    key=f"qaoa_{param_hash}",
    value=statistics,
    ttl=86400  # 24 hours
)
```

6. **DLP Tracking**
```python
dlp_tag = f"QUANTUM-SIM-{timestamp}-{scenario_type}"
manifest = create_export_manifest(
    export_id=dlp_tag,
    data={"parameters": parameters, "results": statistics},
    context_tag="quantum_simulation"
)
```

7. **Response**
```json
{
  "simulation_id": "sim_001",
  "scenario_type": "QAOA",
  "backend": "local",
  "execution_time": 2.3,
  "results": {
    "optimal_energy": -4.5,
    "optimal_state": "1010",
    "success_probability": 0.87,
    "measurement_counts": {"0000": 23, "1010": 870, ...}
  },
  "cached": false,
  "dlp_tag": "QUANTUM-SIM-20251116-QAOA"
}
```

### 3. AI Router Flow

**Multi-model AI routing with fallback:**

```
Request → Tool Parse → Validation → Router → Model → Fallback? → Response
```

**Detailed Steps:**

1. **Agent Tool Request** (POST /agent/execute_tool)
```json
{
  "tool_name": "memory_search",
  "parameters": {
    "query": "quantum physics concepts",
    "top_k": 5
  },
  "session_id": "session_001"
}
```

2. **Tool Registry Lookup**
```python
# Check if tool exists
if tool_name not in REGISTERED_TOOLS:
    raise HTTPException(404, "Unknown tool")

# Get handler
handler = TOOL_REGISTRY[tool_name]

# Validate parameters
validate_params(parameters, handler.schema)
```

3. **Multi-Model Router**
```python
# Primary: Claude Sonnet 4
try:
    response = anthropic_client.messages.create(
        model="claude-sonnet-4-20250514",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=4096
    )
    provider = "claude"
    cost = calculate_cost(response.usage, "claude")
except Exception as e:
    # Fallback: GPT-4
    try:
        response = openai_client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=4096
        )
        provider = "openai"
        cost = calculate_cost(response.usage, "gpt4")
    except Exception as e2:
        # Fallback: Local model
        response = local_model.generate(prompt)
        provider = "local"
        cost = 0
```

4. **Tool Execution**
```python
# Execute the actual tool
result = await handler.execute(parameters)

# Format response
tool_result = {
    "success": True,
    "data": result,
    "provider": provider,
    "cost": cost,
    "execution_time": elapsed_time
}
```

5. **Session State Update**
```python
# Update session memory
session_store.update(
    session_id=session_id,
    tool_name=tool_name,
    result=tool_result,
    timestamp=datetime.utcnow()
)
```

6. **Response**
```json
{
  "success": true,
  "tool": "memory_search",
  "results": [
    {"memory_id": "mem_001", "content": "...", "relevance": 0.95},
    {"memory_id": "mem_042", "content": "...", "relevance": 0.88}
  ],
  "metadata": {
    "provider": "claude",
    "cost_usd": 0.0032,
    "execution_time_ms": 230,
    "session_id": "session_001"
  }
}
```

### 4. Telemetry Streaming Flow

**Real-time WebSocket metrics:**

```
WS Connect → Subscribe → Event Loop → Collect → Format → Broadcast
```

**Detailed Steps:**

1. **WebSocket Connection** (WS /sentinel/ws)
```javascript
// Client-side
const ws = new WebSocket('wss://api.aurora.com/sentinel/ws');
ws.onopen = () => console.log('Connected');
ws.onmessage = (event) => handleMetrics(JSON.parse(event.data));
```

2. **Connection Handler**
```python
@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    
    # Add to active connections
    active_connections.add(websocket)
    
    try:
        # Start background tasks
        await asyncio.gather(
            metrics_loop(websocket),
            health_loop(websocket),
            alert_loop(websocket)
        )
    finally:
        active_connections.remove(websocket)
```

3. **Metrics Collection Loop**
```python
async def metrics_loop(websocket: WebSocket):
    while True:
        # Collect system metrics
        metrics = {
            "cpu_percent": psutil.cpu_percent(),
            "memory_percent": psutil.virtual_memory().percent,
            "active_memories": memory_manager.get_tier_count("active"),
            "request_rate": calculate_request_rate(),
            "error_rate": calculate_error_rate()
        }
        
        # Send to client
        await websocket.send_json({
            "type": "metrics",
            "data": metrics,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        await asyncio.sleep(10)  # Every 10 seconds
```

4. **Anomaly Detection**
```python
async def anomaly_detection(metrics):
    # Z-score analysis
    for metric, value in metrics.items():
        z_score = calculate_z_score(value, historical_data[metric])
        
        if abs(z_score) > 3.0:  # 3 sigma threshold
            alert = {
                "severity": "high" if abs(z_score) > 4.0 else "medium",
                "metric": metric,
                "value": value,
                "z_score": z_score,
                "message": f"Anomaly detected in {metric}"
            }
            
            # Broadcast alert
            await broadcast_alert(alert)
```

5. **Alert Broadcasting**
```python
async def broadcast_alert(alert):
    # Send to all connected clients
    for websocket in active_connections:
        try:
            await websocket.send_json({
                "type": "alert",
                "data": alert,
                "timestamp": datetime.utcnow().isoformat()
            })
        except Exception:
            # Client disconnected, remove
            active_connections.remove(websocket)
```

## 📊 Data Transformation Examples

### Memory Vector Encoding

```python
# Input text
text = "What is quantum entanglement in simple terms?"

# Tokenization
tokens = tokenizer.encode(text)  # [2341, 8923, 1234, ...]

# Embedding (10K dimensions)
embedding = embedding_model.embed(tokens)
# [0.123, -0.456, 0.789, ..., 0.234]  # 10,000 values

# Normalization
normalized = embedding / np.linalg.norm(embedding)

# Quantum properties overlay
magnitude = np.linalg.norm(embedding)  # Euclidean norm
phase = np.arctan2(embedding[1], embedding[0])  # Complex phase

# Cultural scoring
cultural_score = cask.score(text)  # 0.0 - 1.0

# Final memory vector
memory_vector = {
    "embedding": normalized.tolist(),
    "magnitude": float(magnitude),
    "phase": float(phase),
    "cultural_score": float(cultural_score),
    "dimensions": 10000
}
```

### Quantum State Transformation

```python
# Classical problem → Quantum circuit
problem = {
    "type": "max_cut",
    "graph": [[0,1], [1,2], [2,3], [3,0], [0,2]]
}

# Build Hamiltonian
hamiltonian = build_maxcut_hamiltonian(problem["graph"])
# H = Σ (1 - Z_i ⊗ Z_j) for edges (i,j)

# QAOA circuit
circuit = QuantumCircuit(4, 4)  # 4 qubits, 4 classical bits

# Initial state |+⟩⊗n
for qubit in range(4):
    circuit.h(qubit)

# QAOA layers
for layer in range(2):
    # Problem Hamiltonian (U_C)
    for edge in problem["graph"]:
        circuit.rzz(gamma[layer], edge[0], edge[1])
    
    # Mixer Hamiltonian (U_B)
    for qubit in range(4):
        circuit.rx(beta[layer], qubit)

# Measurement
circuit.measure_all()

# Execute and get results
result = execute(circuit, backend).result()
counts = result.get_counts()

# Post-processing
optimal_bitstring = max(counts, key=counts.get)
optimal_energy = calculate_energy(optimal_bitstring, hamiltonian)
```

## 🔒 Security Data Flow

### DLP Tagging Throughout Pipeline

```python
# Entry point
request_id = generate_uuid()
dlp_tag = f"REQ-{request_id}-{timestamp}"

# Stage 1: API Gateway
gateway_manifest = {
    "stage": "gateway",
    "dlp_tag": dlp_tag,
    "client_ip": request.client.host,
    "endpoint": request.url.path,
    "timestamp": datetime.utcnow()
}

# Stage 2: Service Processing
service_manifest = {
    "stage": "service",
    "parent_tag": dlp_tag,
    "dlp_tag": f"{dlp_tag}-SERVICE",
    "processing_steps": [
        "validation",
        "transformation",
        "execution"
    ]
}

# Stage 3: Data Storage
storage_manifest = {
    "stage": "storage",
    "parent_tag": f"{dlp_tag}-SERVICE",
    "dlp_tag": f"{dlp_tag}-STORAGE",
    "data_hash": sha256(data),
    "storage_tier": "active"
}

# Stage 4: Response
response_manifest = {
    "stage": "response",
    "root_tag": dlp_tag,
    "lineage": [
        gateway_manifest["dlp_tag"],
        service_manifest["dlp_tag"],
        storage_manifest["dlp_tag"]
    ],
    "completion_timestamp": datetime.utcnow()
}

# Complete audit trail
audit_trail = {
    "request_id": request_id,
    "stages": [gateway_manifest, service_manifest, storage_manifest, response_manifest],
    "total_duration_ms": calculate_duration(),
    "success": True
}
```

## 📚 Related Pages

- [[Architecture Overview]] - System design
- [[System Topology]] - Component interactions
- [[API Catalog]] - All endpoints
- [[Memory API]] - Memory system endpoints
- [[Quantum API]] - Quantum simulation endpoints

---

**Next Steps:**
- Explore [[AuMemManager]] for memory system details
- Check [[Quantum Simulator]] for quantum capabilities
- Review [[R2 Telemetry]] for observability setup
