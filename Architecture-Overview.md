# Architecture Overview

Aurora CloudBank Symbolic follows a **layered, modular architecture** designed for enterprise-scale deployment with quantum-symbolic capabilities.

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Client Layer                              │
│  Web UI • REST API • WebSocket • CLI • SDK                  │
└───────────────────┬─────────────────────────────────────────┘
                    │
┌───────────────────▼─────────────────────────────────────────┐
│                FastAPI Gateway (api/aurora_api.py)           │
│  • Rate Limiting  • CSRF Protection  • Authentication       │
│  • Route Management  • 183 Endpoints  • Error Handling      │
└───────────────────┬─────────────────────────────────────────┘
                    │
        ┌───────────┼───────────┬──────────────┐
        │           │           │              │
┌───────▼──┐  ┌─────▼────┐  ┌──▼──────┐  ┌───▼──────────┐
│  Memory  │  │ Quantum  │  │   AI    │  │ Telemetry   │
│  System  │  │ Engine   │  │ Router  │  │ & Ethics    │
└──────────┘  └──────────┘  └─────────┘  └──────────────┘
     │             │              │              │
┌────▼─────────────▼──────────────▼──────────────▼────────┐
│              Core Infrastructure                          │
│  • Symbolic Engine  • DLP Tracker  • Security Layer     │
│  • Event Bus  • State Management  • Configuration       │
└───────────────────────────────────────────────────────────┘
```

## 📦 Layered Architecture

### 1️⃣ **Presentation Layer**
- **Web UI**: React-based dashboards (Synergy, Monitoring)
- **REST API**: 183 FastAPI endpoints across 17 routers
- **WebSocket**: Real-time telemetry streaming (`/sentinel/ws`)
- **CLI**: Command-line interface (`aurora_cli.py`, command chain tools)
- **SDK**: Python SDK for programmatic access

### 2️⃣ **API Gateway Layer** 
Located in `api/aurora_api.py` (1,985 lines)

**Responsibilities:**
- Route registration and management
- Security middleware (rate limiting, CSRF, auth)
- Request validation and response formatting
- Error handling and logging
- CORS configuration
- Health check endpoints

**Key Routers:**
- `/memory/*` - AuMemManager operations (11 endpoints)
- `/quantum/*` - Quantum simulation (13 endpoints)
- `/agent/*` - ChatGPT Agent Mode (tool registry)
- `/sentinel/*` - Resilience monitoring (16 endpoints)
- `/monitoring/*` - Behavioral drift (12 endpoints)
- `/hr_system/*` - Staffing analysis (4 endpoints)
- `/gumas/*` - Ethics validation (11 endpoints)

### 3️⃣ **Service Layer**

#### **Memory System** (`modules/aumemmanager/`)
- **HierarchicalMemoryManager**: 56K+ capacity multi-tier system
- **Quantum Properties**: Magnitude, phase, entanglement
- **Vector Encoding**: 10K-dimensional symbolic vectors
- **Attention Scoring**: Cultural awareness (CASK)
- **Auto-Compression**: Tier migration and archival

#### **Quantum Engine** (`modules/quantum_simulator/`)
- **QuantumOrchestrator**: Scenario execution
- **ScenarioEngine**: QAOA, VQE, chemistry, optimization
- **Cloud Backends**: AWS, Azure, IBM, Google integration
- **Quantum Forge v3**: Advanced quantum workflows
- **Entanglement Networks**: Quantum state management

#### **AI Interface** (`src/integrations/`)
- **Multi-Model Routing**: Claude, GPT, quantum reasoning
- **Fallback Chains**: Automatic provider failover
- **Cost Analytics**: Per-request cost tracking
- **Session Management**: State persistence
- **Tool Registry**: ChatGPT Agent Mode integration

#### **Telemetry System** (`modules/resilience_sentinel/`)
- **R-2 Telemetry**: Distributed tracing
- **Metrics Collection**: Prometheus-compatible export
- **Anomaly Detection**: Z-score, trend analysis
- **Alert Management**: Severity-based notifications
- **Dashboard Integration**: Grafana templates

#### **Ethics & Drift** (`modules/gumas/`, `src/monitoring/`)
- **Ethics Engine**: 7-rule compliance validation
- **Drift Detection**: Z-score behavioral monitoring
- **Intervention System**: Block, throttle, suspend actions
- **Audit Trails**: DLP-compliant logging
- **Violation Tracking**: Historical analysis

### 4️⃣ **Core Infrastructure Layer** (`src/`)

#### **Symbolic Engine** (`src/aurora/core/symbolic_engine.py`)
- Chain notation processor (`#001//999//`)
- T1/SRB anchor management
- Phase execution orchestration
- State tracking and validation

#### **DLP Tracker** (`src/core/native_dlp_export.py`)
- Data lineage protocol enforcement
- Context tag management
- Symbolic hash validation
- Export manifest creation

#### **Security** (`src/middleware/`)
- Rate limiting (per-IP, per-route)
- CSRF protection
- Authentication tokens
- Input validation

#### **Event Bus**
- Component communication
- WebSocket broadcasting
- State change notifications

## 🔄 Data Flow Patterns

### Request Flow Example: Memory Storage

```
1. Client POST /memory/create
   ↓
2. FastAPI Gateway
   - Rate limit check
   - CSRF validation
   - Auth verification
   ↓
3. Memory Router (modules/aumemmanager/api_integration.py)
   - Request validation
   - DLP tag creation
   ↓
4. HierarchicalMemoryManager
   - Vector encoding (10K dimensions)
   - Quantum properties calculation
   - Cultural score integration
   - Tier assignment (active/working/archived)
   ↓
5. Storage Backend
   - In-memory cache (active tier)
   - Compressed storage (working tier)
   - Persistent archive
   ↓
6. DLP Export
   - Create lineage manifest
   - Generate context tags
   - Log to audit trail
   ↓
7. Response Generation
   - Memory ID
   - Storage tier
   - Retrieval hints
   ↓
8. Client receives memory_id
```

### WebSocket Streaming: Telemetry

```
1. Client WS /sentinel/ws
   ↓
2. WebSocket Handler
   - Connection upgrade
   - Subscription setup
   ↓
3. Event Loop
   ├─> Metrics collector (async)
   ├─> Anomaly detector (async)
   ├─> Alert manager (async)
   └─> Dashboard updater (async)
   ↓
4. Real-time Broadcasting
   - Health checks every 30s
   - Metrics push on change
   - Alerts on threshold breach
   ↓
5. Client receives updates
```

## 🔌 Integration Points

### External Systems
- **Quantum Cloud Providers**: AWS Braket, Azure Quantum, IBM Quantum, Google Cirq
- **AI Providers**: Anthropic Claude, OpenAI GPT, local models
- **Monitoring**: Prometheus, Grafana, OpenTelemetry collectors
- **Storage**: PostgreSQL, Redis, S3-compatible object storage

### Internal Interfaces
- **Module API**: Optional components with graceful degradation
- **Event Bus**: Async message passing between services
- **DLP Protocol**: Cross-module data lineage
- **Security Middleware**: Centralized auth/authz

## 📊 Scalability & Performance

### Horizontal Scaling
- **Stateless API**: All routers can scale independently
- **Kubernetes-Ready**: Manifests in `deployment/kubernetes/`
- **Load Balancing**: Supports standard LB algorithms
- **Session Affinity**: Optional for WebSocket connections

### Performance Characteristics
- **Memory Retrieval**: Sub-millisecond (active tier)
- **Quantum Simulation**: 1-5s (local), 5-30s (cloud)
- **API Response**: < 100ms (95th percentile)
- **WebSocket Latency**: < 50ms message delivery

### Resource Requirements
- **Minimum**: 2 CPU, 4GB RAM (dev mode)
- **Recommended**: 4 CPU, 8GB RAM (production)
- **Optimal**: 8+ CPU, 16GB+ RAM (high throughput)

## 🔒 Security Architecture

### Defense in Depth
1. **Network Layer**: HTTPS/TLS, firewall rules
2. **API Gateway**: Rate limiting, CSRF, validation
3. **Authentication**: Token-based (JWT)
4. **Authorization**: Role-based access control
5. **Data Layer**: Encryption at rest, secure erasure

### Audit & Compliance
- **DLP Tags**: Every operation tracked
- **Audit Trails**: Immutable logs with integrity checks
- **Violation Tracking**: Ethics rule breach monitoring
- **Export Manifests**: Complete data lineage

## 🎯 Design Principles

### 1. **Modular Architecture**
- Each component is independently deployable
- Optional modules with graceful degradation
- Clear interfaces and contracts

### 2. **Fail-Safe Defaults**
- Unknown tools raise exceptions
- Missing modules use mock implementations
- Errors return structured failure responses

### 3. **Observable by Design**
- Every operation emits telemetry
- DLP tags for full traceability
- Real-time monitoring dashboards

### 4. **Quantum-Symbolic Fusion**
- Classical computation where efficient
- Quantum simulation for advantage
- Symbolic AI for reasoning

### 5. **Production-First**
- Comprehensive error handling
- Rate limiting and security
- Horizontal scalability
- Zero HIGH vulnerabilities

## 📚 Related Pages

- [[System Topology]] - Component interaction diagrams
- [[Data Flow]] - Detailed data flow patterns
- [[Project Structure]] - File organization
- [[Deployment]] - Kubernetes and Docker setup

---

**Next Steps:**
- Explore [[System Topology]] for visual component maps
- Review [[Data Flow]] for detailed request/response patterns
- Check [[API Catalog]] for complete endpoint reference
