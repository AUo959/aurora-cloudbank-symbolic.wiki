# Memory API

Complete REST API reference for Aurora's AuMemManager quantum memory system. All endpoints support DLP tracking and quantum property management.

## 🌐 Base URL

```
http://localhost:8000/memory
```

## 🔑 Authentication

All endpoints require Bearer token authentication:

```bash
curl -H "Authorization: Bearer YOUR_TOKEN" \
     http://localhost:8000/memory/health
```

## 📍 Endpoints

### **Health & Status**

#### `GET /memory/health`

Get memory system health status and capacity metrics.

**Response:**
```json
{
  "status": "healthy",
  "total_capacity": 56000,
  "used_capacity": 12543,
  "utilization": 0.224,
  "tier_status": {
    "ACTIVE": {"capacity": 5000, "used": 3421, "utilization": 0.684},
    "WORKING": {"capacity": 50000, "used": 9122, "utilization": 0.182},
    "ARCHIVED": {"capacity": 1000000, "used": 0, "utilization": 0.0}
  },
  "coherence_avg": 0.87,
  "timestamp": "2025-11-16T10:30:00Z"
}
```

**Example:**
```python
import httpx

async with httpx.AsyncClient() as client:
    response = await client.get(
        "http://localhost:8000/memory/health",
        headers={"Authorization": f"Bearer {token}"}
    )
    health = response.json()
    print(f"Memory utilization: {health['utilization']:.1%}")
```

---

### **Memory CRUD Operations**

#### `POST /memory/create`

Create a new memory with quantum properties.

**Request Body:**
```json
{
  "content": "Knowledge to store",
  "memory_type": "AGENT",
  "tier": "ACTIVE",
  "cultural_score": 0.85,
  "aurora_anchors": ["T1:42", "SRB:1337"],
  "context_tag": "agent_creation_001",
  "metadata": {
    "source": "reasoning_engine",
    "confidence": 0.9
  }
}
```

**Parameters:**
- `content` (string, required): Memory content (max 100KB)
- `memory_type` (enum, required): `AGENT`, `FACTION`, `EVENT`, `KNOWLEDGE`, `DECISION`
- `tier` (enum, optional): `ACTIVE`, `WORKING`, `ARCHIVED` (default: `WORKING`)
- `cultural_score` (float, optional): CASK integration score 0-1 (default: 0.5)
- `aurora_anchors` (list, optional): T1/SRB anchor tags
- `context_tag` (string, required): DLP context tag for traceability
- `metadata` (object, optional): Additional metadata

**Response:**
```json
{
  "id": "mem_abc123",
  "created_at": "2025-11-16T10:30:00Z",
  "tier": "ACTIVE",
  "quantum_properties": {
    "magnitude": 0.78,
    "phase": 1.57,
    "coherence": 1.0
  },
  "dlp_seal": "sha256:abcdef..."
}
```

**Example:**
```python
async def create_memory(content: str, context_tag: str):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/memory/create",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "content": content,
                "memory_type": "KNOWLEDGE",
                "tier": "WORKING",
                "cultural_score": 0.7,
                "aurora_anchors": ["T1:100", "SRB:2000"],
                "context_tag": context_tag
            }
        )
        return response.json()

memory = await create_memory("Aurora quantum principle", "kb_add_001")
print(f"Created memory: {memory['id']}")
```

---

#### `GET /memory/{memory_id}`

Retrieve memory by ID with quantum properties.

**Path Parameters:**
- `memory_id` (string, required): Memory identifier

**Query Parameters:**
- `include_entangled` (boolean, optional): Include entangled memories (default: false)
- `refresh_coherence` (boolean, optional): Refresh quantum coherence (default: false)

**Response:**
```json
{
  "id": "mem_abc123",
  "content": "Knowledge to store",
  "memory_type": "AGENT",
  "tier": "ACTIVE",
  "created_at": "2025-11-16T10:30:00Z",
  "last_accessed": "2025-11-16T10:35:00Z",
  "access_count": 5,
  "cultural_score": 0.85,
  "quantum_properties": {
    "magnitude": 0.78,
    "phase": 1.57,
    "coherence": 0.95,
    "entangled_ids": ["mem_def456", "mem_ghi789"]
  },
  "metadata": {"source": "reasoning_engine"},
  "dlp_seal": "sha256:abcdef..."
}
```

**Example:**
```python
async def get_memory(memory_id: str, refresh: bool = False):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"http://localhost:8000/memory/{memory_id}",
            headers={"Authorization": f"Bearer {token}"},
            params={"refresh_coherence": refresh}
        )
        return response.json()

memory = await get_memory("mem_abc123", refresh=True)
print(f"Coherence: {memory['quantum_properties']['coherence']:.2f}")
```

---

#### `PUT /memory/{memory_id}`

Update memory content and metadata.

**Path Parameters:**
- `memory_id` (string, required): Memory identifier

**Request Body:**
```json
{
  "content": "Updated knowledge",
  "cultural_score": 0.9,
  "metadata": {"updated": true},
  "context_tag": "memory_update_001"
}
```

**Response:**
```json
{
  "id": "mem_abc123",
  "updated_at": "2025-11-16T10:40:00Z",
  "version": 2,
  "dlp_seal": "sha256:newsha..."
}
```

---

#### `DELETE /memory/{memory_id}`

Delete memory and collapse entanglements.

**Path Parameters:**
- `memory_id` (string, required): Memory identifier

**Query Parameters:**
- `context_tag` (string, required): DLP context tag for deletion audit

**Response:**
```json
{
  "deleted": true,
  "id": "mem_abc123",
  "entanglements_collapsed": 3,
  "timestamp": "2025-11-16T10:45:00Z"
}
```

**Example:**
```python
async def delete_memory(memory_id: str):
    async with httpx.AsyncClient() as client:
        response = await client.delete(
            f"http://localhost:8000/memory/{memory_id}",
            headers={"Authorization": f"Bearer {token}"},
            params={"context_tag": "memory_cleanup_001"}
        )
        return response.json()

result = await delete_memory("mem_abc123")
print(f"Collapsed {result['entanglements_collapsed']} entanglements")
```

---

### **Search & Query**

#### `POST /memory/search`

Semantic search across memories with quantum ranking.

**Request Body:**
```json
{
  "query": "quantum computing principles",
  "limit": 10,
  "tier": "ACTIVE",
  "memory_types": ["KNOWLEDGE", "DECISION"],
  "min_cultural_score": 0.6,
  "use_quantum_ranking": true,
  "context_tag": "search_001"
}
```

**Parameters:**
- `query` (string, required): Semantic search query
- `limit` (integer, optional): Max results (default: 10, max: 100)
- `tier` (enum, optional): Filter by tier
- `memory_types` (list, optional): Filter by memory types
- `min_cultural_score` (float, optional): Minimum CASK score
- `use_quantum_ranking` (boolean, optional): Use quantum properties for ranking (default: true)
- `context_tag` (string, required): DLP context tag

**Response:**
```json
{
  "results": [
    {
      "id": "mem_abc123",
      "content": "Quantum computing uses...",
      "similarity_score": 0.89,
      "quantum_score": 0.85,
      "tier": "ACTIVE",
      "created_at": "2025-11-16T10:30:00Z"
    }
  ],
  "total_results": 1,
  "search_time_ms": 45
}
```

**Example:**
```python
async def search_memories(query: str, limit: int = 10):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            "http://localhost:8000/memory/search",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "query": query,
                "limit": limit,
                "use_quantum_ranking": True,
                "context_tag": "search_request"
            }
        )
        return response.json()

results = await search_memories("AI ethics principles", limit=5)
for result in results["results"]:
    print(f"[{result['quantum_score']:.2f}] {result['content'][:50]}...")
```

---

#### `POST /memory/batch-retrieve`

Retrieve multiple memories in a single request.

**Request Body:**
```json
{
  "memory_ids": ["mem_001", "mem_002", "mem_003"],
  "include_quantum_properties": true,
  "context_tag": "batch_retrieve_001"
}
```

**Response:**
```json
{
  "memories": [
    {"id": "mem_001", "content": "...", "quantum_properties": {...}},
    {"id": "mem_002", "content": "...", "quantum_properties": {...}}
  ],
  "found": 2,
  "missing": ["mem_003"]
}
```

---

### **Tier Management**

#### `POST /memory/{memory_id}/promote`

Promote memory to higher tier (WORKING → ACTIVE).

**Path Parameters:**
- `memory_id` (string, required): Memory identifier

**Request Body:**
```json
{
  "target_tier": "ACTIVE",
  "context_tag": "promotion_001"
}
```

**Response:**
```json
{
  "id": "mem_abc123",
  "previous_tier": "WORKING",
  "current_tier": "ACTIVE",
  "promoted_at": "2025-11-16T10:50:00Z"
}
```

---

#### `POST /memory/{memory_id}/demote`

Demote memory to lower tier (ACTIVE → WORKING or WORKING → ARCHIVED).

**Path Parameters:**
- `memory_id` (string, required): Memory identifier

**Request Body:**
```json
{
  "target_tier": "WORKING",
  "context_tag": "demotion_001"
}
```

**Response:**
```json
{
  "id": "mem_abc123",
  "previous_tier": "ACTIVE",
  "current_tier": "WORKING",
  "demoted_at": "2025-11-16T10:55:00Z"
}
```

---

### **Quantum Operations**

#### `POST /memory/{memory_id}/entangle`

Create quantum entanglement with another memory.

**Path Parameters:**
- `memory_id` (string, required): Source memory identifier

**Request Body:**
```json
{
  "target_memory_id": "mem_def456",
  "strength": 0.85,
  "context_tag": "entanglement_001"
}
```

**Response:**
```json
{
  "source_id": "mem_abc123",
  "target_id": "mem_def456",
  "entanglement_strength": 0.85,
  "bidirectional": true,
  "created_at": "2025-11-16T11:00:00Z"
}
```

**Example:**
```python
async def entangle_memories(mem_a: str, mem_b: str, strength: float = 0.8):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"http://localhost:8000/memory/{mem_a}/entangle",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "target_memory_id": mem_b,
                "strength": strength,
                "context_tag": "entangle_related"
            }
        )
        return response.json()

result = await entangle_memories("mem_001", "mem_002", 0.9)
print(f"Entanglement strength: {result['entanglement_strength']:.2f}")
```

---

#### `GET /memory/{memory_id}/entangled`

Get all memories entangled with given memory.

**Path Parameters:**
- `memory_id` (string, required): Memory identifier

**Query Parameters:**
- `min_strength` (float, optional): Minimum entanglement strength (default: 0.5)

**Response:**
```json
{
  "memory_id": "mem_abc123",
  "entangled_memories": [
    {
      "id": "mem_def456",
      "strength": 0.85,
      "content": "Related knowledge..."
    }
  ],
  "total_entangled": 1
}
```

---

#### `POST /memory/{memory_id}/refresh-coherence`

Refresh quantum coherence (quantum error correction).

**Path Parameters:**
- `memory_id` (string, required): Memory identifier

**Response:**
```json
{
  "id": "mem_abc123",
  "previous_coherence": 0.65,
  "current_coherence": 1.0,
  "refreshed_at": "2025-11-16T11:05:00Z"
}
```

---

### **Analytics & Monitoring**

#### `GET /memory/stats`

Get comprehensive memory system statistics.

**Response:**
```json
{
  "total_memories": 12543,
  "by_tier": {
    "ACTIVE": 3421,
    "WORKING": 9122,
    "ARCHIVED": 0
  },
  "by_type": {
    "AGENT": 2500,
    "KNOWLEDGE": 8000,
    "DECISION": 1500,
    "EVENT": 543
  },
  "avg_coherence": 0.87,
  "avg_magnitude": 0.72,
  "total_entanglements": 15680,
  "promotions_last_24h": 125,
  "demotions_last_24h": 87
}
```

---

#### `GET /memory/metrics`

Get Prometheus metrics for monitoring.

**Response (text/plain):**
```
# HELP memory_total_count Total number of memories
# TYPE memory_total_count gauge
memory_total_count 12543

# HELP memory_tier_count Memories by tier
# TYPE memory_tier_count gauge
memory_tier_count{tier="ACTIVE"} 3421
memory_tier_count{tier="WORKING"} 9122

# HELP memory_coherence_avg Average coherence score
# TYPE memory_coherence_avg gauge
memory_coherence_avg 0.87
```

---

## 🔧 SDK Usage

### **Python SDK**

```python
from modules.aumemmanager import (
    HierarchicalMemoryManager,
    MemoryType,
    MemoryTier
)

# Initialize manager (singleton)
from modules.aumemmanager.api_integration import memory_manager

# Create memory
memory_id = await memory_manager.create_memory(
    content="Knowledge to store",
    memory_type=MemoryType.KNOWLEDGE,
    tier=MemoryTier.WORKING,
    cultural_score=0.8,
    aurora_anchors=["T1:42"],
    context_tag="sdk_create"
)

# Retrieve memory
memory = await memory_manager.retrieve_memory(memory_id)
print(f"Content: {memory.content}")
print(f"Coherence: {memory.quantum_properties.coherence:.2f}")

# Search memories
results = await memory_manager.search_semantic(
    query="quantum principles",
    limit=10,
    tier=MemoryTier.ACTIVE
)

# Entangle memories
await memory_manager.create_entanglement(
    memory_id_a=memory_id,
    memory_id_b="mem_other",
    strength=0.85
)

# Get health
health = await memory_manager.get_health()
print(f"Utilization: {health.utilization:.1%}")
```

---

## ⚠️ Error Handling

### **Error Response Format**

```json
{
  "error": "MemoryNotFound",
  "message": "Memory mem_abc123 not found",
  "status_code": 404,
  "timestamp": "2025-11-16T11:10:00Z"
}
```

### **Common Error Codes**

| Code | Error | Description |
|------|-------|-------------|
| 400 | BadRequest | Invalid parameters or malformed request |
| 401 | Unauthorized | Missing or invalid authentication token |
| 404 | MemoryNotFound | Memory ID does not exist |
| 409 | TierCapacityExceeded | Target tier at capacity |
| 422 | ValidationError | Request validation failed |
| 429 | RateLimitExceeded | Too many requests |
| 500 | InternalServerError | Server-side error |

---

## 🎯 Best Practices

1. **Always provide context_tag** for DLP compliance
2. **Use batch endpoints** for multiple operations
3. **Enable quantum ranking** for better search results
4. **Monitor coherence** and refresh when < 0.7
5. **Handle 429 errors** with exponential backoff
6. **Use tier promotion** for frequently accessed memories

---

## 📚 Related Pages

- [[AuMemManager]] - Memory system overview
- [[Memory-Tiers]] - Tier management details
- [[Quantum-Properties]] - Quantum property formulas
- [[API-Catalog]] - Complete API reference

## 🎓 Next Steps

1. Try the [[Quick-Start]] guide for first API call
2. Review [[Testing]] for API integration tests
3. Check [[Code-Style]] for SDK usage patterns
4. Explore [[Data-Flow]] for memory system integration
