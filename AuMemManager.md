# AuMemManager - Quantum Memory System

The world's first production quantum-symbolic memory system with 56,000+ capacity.

## 🧠 Overview

**AuMemManager** (Aurora Memory Manager) is a hierarchical memory system that combines:
- Vector Symbolic Architecture (VSA)
- Quantum properties (magnitude, phase, entanglement)
- Cultural awareness scoring (CASK)
- Multi-tier storage (active, working, archived)
- Attention-based retrieval

**Location**: `modules/aumemmanager/`

## 🎯 Key Features

### 1. Hierarchical Memory Tiers

```python
from modules.aumemmanager import HierarchicalMemoryManager, MemoryType

# Initialize with 56K+ capacity
memory = HierarchicalMemoryManager(
    max_active_memories=1000,  # Hot tier (sub-ms)
    max_working_memories=5000,  # Warm tier (<10ms)
    max_archived_memories=50000  # Cold tier (<100ms)
)
```

**Tier Assignment Logic:**
- **Active Tier** (importance > 7.0): In-memory cache, sub-millisecond access
- **Working Tier** (5.0 < importance ≤ 7.0): Compressed storage, <10ms access
- **Archived Tier** (importance ≤ 5.0): Persistent storage, <100ms access

**Auto-Migration:**
- Memories automatically move between tiers based on:
  - Access frequency
  - Recency
  - Importance score
  - Available capacity

### 2. Quantum Properties

Every memory has quantum-inspired properties:

```python
memory_id = memory.add_memory(
    content={"text": "Quantum entanglement explained"},
    memory_type=MemoryType.AGENT,
    importance=9.5,
    quantum_properties={
        "magnitude": 2.0,  # Strength/intensity (0.0 - 10.0)
        "phase": 1.57,     # Rotational state (0.0 - 2π)
        "entanglement": 0.8  # Correlation strength (0.0 - 1.0)
    }
)
```

**Quantum Property Calculations:**

```python
# Magnitude (vector norm)
magnitude = sqrt(sum(x^2 for x in embedding_vector))

# Phase (complex representation)
phase = arctan2(embedding[1], embedding[0])

# Entanglement (cross-correlation with context)
entanglement = cosine_similarity(memory_vec, context_vec)
```

### 3. Vector Symbolic Architecture

10,000-dimensional vector encoding:

```python
# Automatic encoding on storage
memory.add_memory(
    content={"query": "What is AI safety?"},
    memory_type=MemoryType.CONCEPT,
    importance=8.0
)

# Internal: Text → 10K vector
# Uses sentence transformers + geometric algebra
```

**Vector Operations:**
- **Binding**: Combine concepts (vector multiplication)
- **Bundling**: Merge similar memories (vector addition)
- **Permutation**: Rotate vector space (circular convolution)
- **Resonance**: Find related memories (cosine similarity)

### 4. Cultural Awareness (CASK)

Cultural Awareness Scoring Kit integration:

```python
# Add memory with cultural context
memory_id = memory.add_memory(
    content={
        "text": "Traditional medicine practices",
        "culture": "indigenous",
        "region": "amazonian"
    },
    memory_type=MemoryType.CULTURAL,
    importance=7.5,
    cultural_score=0.95  # High cultural significance
)

# Retrieve with cultural filtering
results = memory.retrieve_memories(
    query="healing practices",
    top_k=10,
    cultural_score=0.8  # Only culturally relevant (≥ 0.8)
)
```

### 5. Attention-Based Retrieval

Multi-factor scoring for memory search:

```python
results = memory.retrieve_memories(
    query="quantum physics concepts",
    top_k=5,
    filters={
        "memory_type": MemoryType.CONCEPT,
        "min_importance": 7.0,
        "created_after": "2025-01-01"
    }
)

# Scoring factors:
# 1. Semantic similarity (40%)
# 2. Importance weight (25%)
# 3. Recency boost (20%)
# 4. Access frequency (10%)
# 5. Cultural relevance (5%)
```

## 📦 API Reference

### Core Operations

#### Create Memory

**Endpoint**: `POST /memory/create`

```json
{
  "content": {
    "text": "Explanation of quantum entanglement",
    "source": "research_paper",
    "timestamp": "2025-11-16T03:00:00Z"
  },
  "memory_type": "AGENT",
  "importance": 8.5,
  "quantum_properties": {
    "magnitude": 1.8,
    "phase": 0.785
  },
  "aurora_anchors": ["T1-QM-001"],
  "cultural_score": 0.7
}
```

**Response**:
```json
{
  "memory_id": "mem_abc123",
  "tier": "active",
  "vector_dimensions": 10000,
  "quantum_state": {
    "magnitude": 1.8,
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

#### Search Memories

**Endpoint**: `GET /memory/search`

```python
# Query parameters
query = "quantum physics"
top_k = 10
memory_type = "CONCEPT"
min_importance = 7.0
cultural_score = 0.8

# cURL example
curl -X GET "https://api.aurora.com/memory/search?query=quantum+physics&top_k=10&memory_type=CONCEPT&min_importance=7.0&cultural_score=0.8"
```

**Response**:
```json
{
  "results": [
    {
      "memory_id": "mem_001",
      "content": {"text": "Quantum entanglement..."},
      "relevance_score": 0.95,
      "importance": 9.0,
      "tier": "active",
      "quantum_properties": {
        "magnitude": 2.1,
        "phase": 1.2
      }
    }
  ],
  "total_found": 10,
  "search_time_ms": 23
}
```

#### Get Memory Details

**Endpoint**: `GET /memory/{memory_id}`

```python
# Retrieve specific memory
memory = memory_manager.get_memory("mem_abc123")

# Response includes full details + access stats
```

#### Update Memory

**Endpoint**: `PUT /memory/{memory_id}`

```json
{
  "importance": 9.0,  # Increase importance
  "quantum_properties": {
    "magnitude": 2.5  # Update quantum state
  }
}
```

#### Delete Memory

**Endpoint**: `DELETE /memory/{memory_id}`

```python
# Soft delete (moves to archived)
memory.archive_memory("mem_abc123")

# Hard delete (permanent removal)
memory.delete_memory("mem_abc123", permanent=True)
```

#### Compress Memories

**Endpoint**: `POST /memory/compress`

Triggers compression of working tier:

```python
# Automatic compression triggered when:
# - Working tier > 80% capacity
# - Memory not accessed in 24 hours
# - Importance < 6.0

compressed_count = memory.compress_working_tier()
```

#### Get Health Metrics

**Endpoint**: `GET /memory/health`

```json
{
  "total_memories": 56234,
  "tier_distribution": {
    "active": 987,
    "working": 4523,
    "archived": 50724
  },
  "capacity_usage": {
    "active": 0.987,  # 98.7% full
    "working": 0.905,
    "archived": 0.014
  },
  "performance": {
    "avg_retrieval_ms": 0.8,
    "avg_storage_ms": 2.3,
    "cache_hit_rate": 0.89
  },
  "compression_stats": {
    "compressed_memories": 4523,
    "compression_ratio": 0.42,  # 58% size reduction
    "last_compression": "2025-11-16T02:00:00Z"
  }
}
```

## 🔬 Advanced Features

### Memory Entanglement

Link related memories:

```python
# Create entangled pair
mem1 = memory.add_memory(content={"text": "Cause"})
mem2 = memory.add_memory(content={"text": "Effect"})

memory.entangle_memories(mem1, mem2, strength=0.9)

# Retrieving one returns correlated memories
results = memory.retrieve_memories(query="Cause", include_entangled=True)
# Returns both mem1 and mem2
```

### Temporal Decay

Importance naturally decays over time:

```python
# Configure decay parameters
memory.set_decay_policy(
    half_life_days=30,  # Importance halves every 30 days
    min_importance=1.0,  # Floor value
    exempt_types=[MemoryType.SYSTEM]  # No decay for system memories
)

# Decay is applied during retrieval scoring
```

### Memory Fusion

Merge similar memories:

```python
# Automatic fusion when similarity > 0.95
similar_memories = memory.find_similar(mem_id, threshold=0.95)

if len(similar_memories) > 0:
    fused_memory = memory.fuse_memories(
        [mem_id] + similar_memories,
        fusion_strategy="weighted_average"
    )
```

## 📊 Performance Characteristics

### Retrieval Speed by Tier

| Tier | Avg Latency | 95th Percentile | 99th Percentile |
|------|-------------|-----------------|-----------------|
| Active | 0.3ms | 0.8ms | 1.2ms |
| Working | 3.2ms | 8.5ms | 12.0ms |
| Archived | 45ms | 98ms | 150ms |

### Capacity Limits

| Configuration | Active | Working | Archived | Total |
|--------------|--------|---------|----------|-------|
| Minimum | 100 | 500 | 5,000 | 5,600 |
| Default | 1,000 | 5,000 | 50,000 | 56,000 |
| Maximum | 10,000 | 50,000 | 500,000 | 560,000 |

### Compression Ratios

| Content Type | Compression Ratio | Space Savings |
|--------------|-------------------|---------------|
| Text | 0.35 | 65% |
| JSON | 0.42 | 58% |
| Vectors | 0.68 | 32% |
| Mixed | 0.45 | 55% |

## 🔧 Configuration

### Initialization Options

```python
from modules.aumemmanager import (
    HierarchicalMemoryManager,
    MemoryType,
    MemoryStatus,
    CompressionStrategy
)

memory = HierarchicalMemoryManager(
    # Capacity
    max_active_memories=1000,
    max_working_memories=5000,
    max_archived_memories=50000,
    
    # Retrieval
    default_top_k=10,
    semantic_weight=0.4,
    importance_weight=0.25,
    recency_weight=0.2,
    
    # Compression
    compression_strategy=CompressionStrategy.ADAPTIVE,
    compression_threshold=0.8,  # Trigger at 80% capacity
    
    # Quantum
    enable_quantum_properties=True,
    quantum_noise_level=0.01,
    
    # Cultural
    enable_cultural_scoring=True,
    cultural_weight=0.05,
    
    # Performance
    cache_enabled=True,
    cache_ttl=3600,  # 1 hour
    async_compression=True
)
```

### Environment Variables

```bash
# .env configuration
AUMEM_MAX_ACTIVE=1000
AUMEM_MAX_WORKING=5000
AUMEM_MAX_ARCHIVED=50000
AUMEM_VECTOR_DIMENSIONS=10000
AUMEM_ENABLE_COMPRESSION=true
AUMEM_COMPRESSION_STRATEGY=adaptive
AUMEM_CACHE_TTL=3600
AUMEM_ENABLE_QUANTUM=true
AUMEM_ENABLE_CULTURAL=true
```

## 📚 Related Pages

- [[Memory Tiers]] - Detailed tier management
- [[Quantum Properties]] - Quantum state calculations
- [[Memory API]] - Complete REST API reference
- [[Architecture Overview]] - System integration

---

**Next Steps:**
- Explore [[Memory Tiers]] for tier management strategies
- Review [[Quantum Properties]] for quantum calculations
- Check [[Memory API]] for complete endpoint documentation
