# System Topology

Complete component interaction map for Aurora CloudBank Symbolic.

## 🗺️ Component Interaction Map

```
                                  ┌─────────────┐
                                  │   Clients   │
                                  │  Web • CLI  │
                                  └──────┬──────┘
                                         │
                      ┌──────────────────┼──────────────────┐
                      │                  │                  │
                ┌─────▼─────┐     ┌──────▼──────┐    ┌────▼────┐
                │  REST API │     │  WebSocket  │    │   SDK   │
                │ 183 routes│     │  /sentinel  │    │ Python  │
                └─────┬─────┘     └──────┬──────┘    └────┬────┘
                      │                  │                │
         ┌────────────┴──────────────────┴────────────────┘
         │
┌────────▼────────────────────────────────────────────────────────┐
│                    FastAPI Gateway                               │
│                   (api/aurora_api.py)                            │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌────────────────┐ │
│  │ Security │  │  Router  │  │  Health  │  │  Error Handler │ │
│  │Middleware│  │ Registry │  │  Checks  │  │                │ │
│  └──────────┘  └──────────┘  └──────────┘  └────────────────┘ │
└────────┬────────────────────────────────────────────────────────┘
         │
    ┌────┴────┬──────────┬──────────┬──────────┬──────────┬───────┐
    │         │          │          │          │          │       │
┌───▼───┐ ┌───▼───┐  ┌───▼───┐  ┌──▼───┐  ┌───▼───┐  ┌───▼───┐ ┌▼──┐
│Memory │ │Quantum│  │  AI   │  │Telem-│  │Ethics │  │Synergy│ │HR │
│System │ │Engine │  │Router │  │etry  │  │& Drift│  │Dash   │ │Sys│
└───┬───┘ └───┬───┘  └───┬───┘  └──┬───┘  └───┬───┘  └───┬───┘ └┬──┘
    │         │          │          │          │          │       │
    └─────────┴──────────┴──────────┴──────────┴──────────┴───────┘
                               │
              ┌────────────────┴────────────────┐
              │                                  │
         ┌────▼─────┐                    ┌──────▼──────┐
         │ Symbolic │                    │     DLP     │
         │  Engine  │◄───────────────────┤   Tracker   │
         └────┬─────┘                    └─────────────┘
              │
    ┌─────────┴─────────┬─────────────┬──────────────┐
    │                   │             │              │
┌───▼───────┐   ┌───────▼──────┐  ┌──▼──────┐  ┌────▼─────┐
│  T1/SRB   │   │    Chain     │  │  Event  │  │  State   │
│  Anchors  │   │   Notation   │  │   Bus   │  │ Manager  │
└───────────┘   └──────────────┘  └─────────┘  └──────────┘
```

## 🔌 Service Dependencies

### AuMemManager (Memory System)
**Location**: `modules/aumemmanager/`
**Dependencies**:
- **Core**: `numpy`, `json`, `datetime`
- **Optional**: `clifford` (geometric algebra), `faiss` (vector search)
- **Internal**: DLP Tracker (lineage), Cultural Scoring (CASK)

**Provides**:
- `/memory/*` endpoints (11 routes)
- `HierarchicalMemoryManager` API
- Memory search and retrieval
- Quantum property management

**Used By**:
- AI Router (context management)
- Agent Tools (session memory)
- Synergy Dashboard (component state)

### Quantum Simulator
**Location**: `modules/quantum_simulator/`
**Dependencies**:
- **Core**: `qiskit`, `cirq`, `pennylane`
- **Cloud**: AWS SDK, Azure SDK, IBM SDK, Google Cloud
- **Internal**: DLP Tracker, Configuration Manager

**Provides**:
- `/quantum/*` endpoints (13 routes)
- `QuantumOrchestrator` API
- Scenario execution (QAOA, VQE, etc.)
- Cloud backend routing

**Used By**:
- AI Router (quantum reasoning)
- Research modules (quantum algorithms)
- Performance testing (benchmarks)

### AI Interface
**Location**: `src/integrations/`
**Dependencies**:
- **External**: `anthropic`, `openai`, `httpx`
- **Internal**: Cost tracker, session manager, tool registry

**Provides**:
- `/agent/*` endpoints (ChatGPT Agent Mode)
- Multi-model routing
- Fallback chains
- Cost analytics

**Used By**:
- All AI-powered modules
- Command chain dispatcher
- Interactive tools

### Resilience Sentinel (Telemetry)
**Location**: `modules/resilience_sentinel/`
**Dependencies**:
- **Core**: `prometheus_client`, `asyncio`
- **Optional**: `opentelemetry-api`
- **Internal**: Anomaly detector, alert manager

**Provides**:
- `/sentinel/*` endpoints (16 routes)
- WebSocket streaming
- Metrics collection
- Health checks
- Alert management

**Used By**:
- Monitoring Dashboard (visualization)
- Operations (health checks)
- Incident response (alerting)

### Ethics & Drift System
**Location**: `modules/gumas/`, `src/monitoring/`
**Dependencies**:
- **Core**: `scipy` (statistical analysis)
- **Internal**: DLP tracker, audit logger

**Provides**:
- `/gumas/*` endpoints (11 routes)
- `/monitoring/*` endpoints (12 routes)
- Ethics validation
- Drift detection
- Intervention actions

**Used By**:
- AI Router (pre-execution checks)
- Audit systems (compliance)
- Operations (behavior monitoring)

### HR System
**Location**: `modules/hr_system/`
**Dependencies**:
- **Internal**: Memory system, quantum engine

**Provides**:
- `/hr_system/*` endpoints (4 routes)
- Staffing analysis
- Character generation
- Organizational intelligence

**Used By**:
- Fleet operations
- Simulation scenarios
- Resource planning

## 📊 Data Flow Topology

### Memory Storage Flow

```
Client Request
     │
     ▼
┌─────────────────┐
│  FastAPI Route  │
│  POST /memory   │
└────────┬────────┘
         │
         ▼
┌────────────────────────┐
│  Memory Router         │
│  - Validate input      │
│  - Create DLP tag      │
└────────┬───────────────┘
         │
         ▼
┌──────────────────────────────┐
│  HierarchicalMemoryManager   │
│  1. Encode vector (10K dim)  │
│  2. Calculate quantum props  │
│  3. Compute cultural score   │
│  4. Assign tier (active)     │
└────────┬─────────────────────┘
         │
         ▼
┌────────────────────┐
│  Storage Backend   │
│  - In-memory cache │
│  - Compressed tier │
│  - Archive tier    │
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│   DLP Tracker      │
│  - Create manifest │
│  - Log lineage     │
│  - Audit trail     │
└────────┬───────────┘
         │
         ▼
    Response with memory_id
```

### Quantum Simulation Flow

```
Client Request
     │
     ▼
┌──────────────────┐
│  FastAPI Route   │
│ POST /quantum    │
└────────┬─────────┘
         │
         ▼
┌───────────────────────┐
│  Quantum Router       │
│  - Validate scenario  │
│  - Check cache        │
└────────┬──────────────┘
         │
         ▼
┌──────────────────────────┐
│  QuantumOrchestrator     │
│  - Select backend        │
│  - Initialize cache      │
│  - Build circuit        │
└────────┬─────────────────┘
         │
         ├──> Local Simulation
         │    (qiskit/cirq)
         │
         └──> Cloud Backend
              (AWS/Azure/IBM/Google)
              ┌────────────────┐
              │  Cloud API     │
              │  - Submit job  │
              │  - Poll status │
              │  - Get results │
              └────────┬───────┘
                       │
         ┌─────────────┘
         │
         ▼
┌────────────────────┐
│  ScenarioEngine    │
│  - Parse results   │
│  - Calculate stats │
│  - Store in cache  │
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│   DLP Tracker      │
│  - Tag simulation  │
│  - Log parameters  │
└────────┬───────────┘
         │
         ▼
    Response with results
```

### AI Routing Flow

```
Client Request
     │
     ▼
┌──────────────────┐
│  Agent Endpoint  │
│  POST /agent/*   │
└────────┬─────────┘
         │
         ▼
┌───────────────────────────┐
│  ChatGPT Integration      │
│  - Parse tool call        │
│  - Validate permissions   │
└────────┬──────────────────┘
         │
         ▼
┌───────────────────────────┐
│  Tool Registry            │
│  - Lookup handler         │
│  - Check availability     │
└────────┬──────────────────┘
         │
         ├──> Memory Tool
         │    - Retrieve context
         │    - Store results
         │
         ├──> Quantum Tool
         │    - Run simulation
         │    - Return analysis
         │
         └──> Analysis Tool
              - Drift check
              - Ethics validate
              ┌────────────────┐
              │  Multi-Model   │
              │  Router        │
              │  1. Try Claude │
              │  2. Fallback   │
              │     to GPT     │
              └────────┬───────┘
                       │
         ┌─────────────┘
         │
         ▼
┌────────────────────┐
│  Response Builder  │
│  - Format output   │
│  - Add metadata    │
│  - Cost tracking   │
└────────┬───────────┘
         │
         ▼
    Tool execution result
```

### Telemetry Streaming Flow

```
WebSocket Connection
/sentinel/ws
     │
     ▼
┌──────────────────────┐
│  WebSocket Handler   │
│  - Accept connection │
│  - Setup subscription│
└────────┬─────────────┘
         │
         ▼
┌────────────────────────────┐
│  Event Loop (async)        │
│  ┌──────────────────────┐  │
│  │ Metrics Collector    │──┼──> Prometheus
│  │ (every 10s)          │  │
│  └──────────────────────┘  │
│  ┌──────────────────────┐  │
│  │ Health Checker       │──┼──> System status
│  │ (every 30s)          │  │
│  └──────────────────────┘  │
│  ┌──────────────────────┐  │
│  │ Anomaly Detector     │──┼──> Z-score analysis
│  │ (on metric change)   │  │
│  └──────────────────────┘  │
│  ┌──────────────────────┐  │
│  │ Alert Manager        │──┼──> Notifications
│  │ (on threshold)       │  │
│  └──────────────────────┘  │
└────────┬───────────────────┘
         │
         ▼
┌────────────────────────┐
│  Message Formatter     │
│  - JSON serialization  │
│  - Compression         │
└────────┬───────────────┘
         │
         ▼
    WebSocket broadcast
```

## 🔄 Module Interaction Patterns

### Pattern 1: Command Chain Execution

```
#321//. Command
     │
     ▼
┌────────────────────┐
│  Dispatcher        │
│  - Route to cmd    │
└────────┬───────────┘
         │
         ▼
┌────────────────────────┐
│  ComprehensiveSync     │
│  Phase 1: Check        │────┐
│  Phase 2: Stage        │    │
│  Phase 3: Commit       │    │ DLP Tracker
│  Phase 4: Sync         │    │ (all phases)
│  Phase 5: Validate     │    │
│  Phase 6: Verify       │◄───┘
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│  Symbolic Engine       │
│  - Advance T1 anchor   │
│  - Resolve SRB         │
│  - Export manifest     │
└────────────────────────┘
```

### Pattern 2: Memory + Quantum Integration

```
AI Query
     │
     ▼
┌───────────────────┐
│  Memory Retrieval │
│  - Semantic search│
│  - Top K results  │
└────────┬──────────┘
         │
         ▼
┌────────────────────────┐
│  Context Augmentation  │
│  - Add quantum state   │
│  - Cultural scoring    │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│  Quantum Enhancement   │
│  - Run QAOA scenario   │
│  - Optimize parameters │
└────────┬───────────────┘
         │
         ▼
┌────────────────────────┐
│  Response Generation   │
│  - Merge results       │
│  - Format output       │
└────────────────────────┘
```

### Pattern 3: Ethics-Gated Execution

```
Action Request
     │
     ▼
┌────────────────────┐
│  Ethics Engine     │
│  - Check rules     │
│  - Severity check  │
└────────┬───────────┘
         │
    ┌────┴────┐
    │         │
Critical?    Low?
    │         │
    ▼         ▼
 Block     ┌───────────────┐
           │ Drift Check   │
           │ - Z-score     │
           │ - Baseline    │
           └────┬──────────┘
                │
           ┌────┴────┐
           │         │
       Drift?     Normal?
           │         │
           ▼         ▼
      Throttle   Execute
           │         │
           ▼         ▼
      ┌─────────────────┐
      │  Audit Logger   │
      │  - Record       │
      │  - DLP tag      │
      └─────────────────┘
```

## 🌐 Network Topology

### Production Deployment

```
                Internet
                   │
                   ▼
        ┌────────────────────┐
        │   Load Balancer    │
        │  (HAProxy/Nginx)   │
        └──────────┬─────────┘
                   │
     ┌─────────────┼─────────────┐
     │             │             │
     ▼             ▼             ▼
┌─────────┐  ┌─────────┐  ┌─────────┐
│  Pod 1  │  │  Pod 2  │  │  Pod 3  │
│ FastAPI │  │ FastAPI │  │ FastAPI │
└────┬────┘  └────┬────┘  └────┬────┘
     │            │            │
     └────────────┼────────────┘
                  │
     ┌────────────┴────────────┐
     │                         │
     ▼                         ▼
┌──────────┐            ┌──────────────┐
│  Redis   │            │  PostgreSQL  │
│  Cache   │            │   Database   │
└──────────┘            └──────────────┘
     │                         │
     └────────────┬────────────┘
                  │
                  ▼
        ┌──────────────────┐
        │  Monitoring      │
        │  Prometheus      │
        │  Grafana         │
        └──────────────────┘
```

## 📚 Related Pages

- [[Architecture Overview]] - High-level design
- [[Data Flow]] - Detailed request/response patterns
- [[Deployment]] - Kubernetes and Docker setup
- [[API Catalog]] - Complete endpoint reference

---

**Next Steps:**
- Review [[Data Flow]] for detailed patterns
- Explore [[Deployment]] for infrastructure setup
- Check [[API Catalog]] for endpoint documentation
