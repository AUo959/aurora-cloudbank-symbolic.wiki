# Memory Tiers

Aurora's AuMemManager implements a **three-tier hierarchical memory system** inspired by cognitive architecture, providing optimized storage and retrieval across active working memory, stable knowledge storage, and cold archival tiers.

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    Application Layer                         │
│           (Agents, Reasoning, Decision-Making)               │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                 Memory Router                                │
│  • Tier Selection  • Promotion/Demotion  • Load Balancing  │
└────────┬────────────┬───────────────────┬──────────────────┘
         │            │                   │
    ┌────▼───┐  ┌────▼─────┐      ┌─────▼──────┐
    │ ACTIVE │  │ WORKING  │      │  ARCHIVED  │
    │  Tier  │  │   Tier   │      │    Tier    │
    │  L1    │  │    L2    │      │     L3     │
    └────┬───┘  └────┬─────┘      └─────┬──────┘
         │           │                   │
         └───────────┴───────────────────┘
                     │
         ┌───────────▼────────────┐
         │   Quantum Properties   │
         │  Magnitude • Phase     │
         │  Entanglement • CASK   │
         └────────────────────────┘
```

## 📊 Tier Specifications

### **ACTIVE Tier (L1)**
**Purpose:** Hot, frequently accessed memories requiring millisecond latency

| Property | Specification |
|----------|---------------|
| **Capacity** | 5,000 memories (configurable) |
| **Latency Target** | < 5ms p99 |
| **Access Pattern** | 80% of recent accesses |
| **Storage** | In-memory hash table + B-tree index |
| **Quantum State** | Full coherence maintained |
| **TTL** | 24 hours default (access-based extension) |
| **Promotion Trigger** | N/A (top tier) |
| **Demotion Trigger** | 7 days without access OR capacity pressure |

**Optimization Strategy:**
- LRU eviction with access frequency weighting
- Quantum coherence auto-refresh (10s interval)
- Pre-warming from WORKING tier based on prediction
- Zero-copy access for same-process reads

### **WORKING Tier (L2)**
**Purpose:** Stable knowledge base with balanced performance

| Property | Specification |
|----------|---------------|
| **Capacity** | 50,000 memories (configurable) |
| **Latency Target** | < 50ms p99 |
| **Access Pattern** | 18% of accesses (periodic reference) |
| **Storage** | Memory-mapped files + inverted index |
| **Quantum State** | Phase-only coherence (magnitude frozen) |
| **TTL** | 90 days default |
| **Promotion Trigger** | 10+ accesses in 24h OR high cultural_score (>0.8) |
| **Demotion Trigger** | 90 days without access OR capacity pressure |

**Optimization Strategy:**
- Bloom filter for negative lookups (99.9% accuracy)
- Batch promotion/demotion (every 5 minutes)
- Compression for text payloads (ZSTD level 3)
- Semantic clustering for locality

### **ARCHIVED Tier (L3)**
**Purpose:** Cold storage for historical/audit records

| Property | Specification |
|----------|---------------|
| **Capacity** | 1,000,000+ memories (virtually unlimited) |
| **Latency Target** | < 500ms p99 |
| **Access Pattern** | 2% of accesses (archival reference) |
| **Storage** | Object storage (S3/Azure Blob) + manifest |
| **Quantum State** | Hash seal only (coherence lost) |
| **TTL** | Infinite (compliance retention) |
| **Promotion Trigger** | 3+ accesses in 7 days (resurrection) |
| **Demotion Trigger** | N/A (bottom tier) |

**Optimization Strategy:**
- Write-once, read-rarely pattern
- Aggressive compression (ZSTD level 19)
- Manifest-based batch retrieval
- Deduplication via content addressing

## 🔄 Migration Policies

### **Automatic Promotion (Working → Active)**

```python
from modules.aumemmanager import get_memory_manager, MemoryTier

manager = get_memory_manager()

# Promotion triggers:
# 1. Access frequency threshold
memory = manager.retrieve_memory("high_freq_id")
if memory.access_count > 10 and memory.tier == MemoryTier.WORKING:
    manager.promote_memory(memory.id, MemoryTier.ACTIVE)

# 2. High cultural score (CASK integration)
if memory.cultural_score > 0.8:
    manager.promote_memory(memory.id, MemoryTier.ACTIVE)

# 3. Manual override with DLP tracking
manager.promote_memory(
    memory_id="critical_knowledge",
    target_tier=MemoryTier.ACTIVE,
    context_tag="manual_promotion_001"
)
```

### **Automatic Demotion (Active → Working)**

```python
# Demotion triggers:
# 1. Age without access
from datetime import datetime, timedelta

stale_threshold = datetime.now() - timedelta(days=7)
for memory in manager.list_active_memories():
    if memory.last_accessed < stale_threshold:
        manager.demote_memory(memory.id, MemoryTier.WORKING)

# 2. Capacity pressure (LRU eviction)
if manager.get_tier_capacity(MemoryTier.ACTIVE) > 0.95:
    manager.evict_lru(
        tier=MemoryTier.ACTIVE,
        target_tier=MemoryTier.WORKING,
        count=500  # Free 10% capacity
    )

# 3. Quantum coherence decay
for memory in manager.list_active_memories():
    if memory.coherence_score < 0.3:
        manager.demote_memory(memory.id, MemoryTier.WORKING)
```

### **Archival (Working → Archived)**

```python
# Archival triggers:
# 1. Retention policy (90-day default)
from datetime import datetime, timedelta

archive_threshold = datetime.now() - timedelta(days=90)
batch = manager.list_working_memories(
    last_accessed_before=archive_threshold
)
manager.archive_batch(batch, context_tag="retention_policy_001")

# 2. Manual archival with audit trail
manager.archive_memory(
    memory_id="historical_event",
    retention_years=7,  # Compliance requirement
    context_tag="compliance_archive"
)
```

### **Resurrection (Archived → Working)**

```python
# Resurrection triggers:
# 1. Repeated access pattern
archived_memory = manager.retrieve_memory("old_knowledge")
if archived_memory.access_count_since_archive > 3:
    manager.resurrect_memory(
        memory_id=archived_memory.id,
        target_tier=MemoryTier.WORKING,
        context_tag="resurrection_001"
    )

# 2. Bulk resurrection for analysis
historical_batch = manager.search_archived(
    query="2024 quarterly reports",
    limit=1000
)
manager.resurrect_batch(
    memory_ids=[m.id for m in historical_batch],
    context_tag="historical_analysis"
)
```

## 📈 Performance Characteristics

### **Latency Profiles**

| Operation | ACTIVE | WORKING | ARCHIVED |
|-----------|--------|---------|----------|
| Single Read | 2-5ms | 20-50ms | 200-500ms |
| Batch Read (100) | 50-100ms | 500ms-2s | 5-30s |
| Write | 3-8ms | 30-80ms | 100-1000ms |
| Search (semantic) | 10-50ms | 100-500ms | 1-10s |
| Promote/Demote | 5-15ms | 50-200ms | N/A |

### **Throughput**

| Tier | Read QPS | Write QPS | Total Capacity |
|------|----------|-----------|----------------|
| ACTIVE | 10,000+ | 2,000+ | 5,000 memories |
| WORKING | 2,000+ | 500+ | 50,000 memories |
| ARCHIVED | 200+ | 50+ | 1,000,000+ memories |

### **Resource Consumption**

```
ACTIVE Tier:
  Memory: ~500MB (100KB avg per memory)
  CPU: 5-10% (1 core baseline)
  Disk: 0 (pure in-memory)

WORKING Tier:
  Memory: ~2GB (mmap + indexes)
  CPU: 2-5% (background compaction)
  Disk: ~5GB (compressed storage)

ARCHIVED Tier:
  Memory: ~100MB (manifest cache)
  CPU: <1% (async background sync)
  Disk: Unlimited (object storage)
```

## 🎯 Best Practices

### **1. Tier Selection Strategy**

```python
def select_initial_tier(memory_metadata):
    """Smart tier selection based on memory characteristics"""
    
    # High-value knowledge → ACTIVE
    if memory_metadata.get("cultural_score", 0) > 0.8:
        return MemoryTier.ACTIVE
    
    # Agent working memory → ACTIVE
    if memory_metadata.get("type") == "AGENT":
        return MemoryTier.ACTIVE
    
    # Historical/compliance data → ARCHIVED
    if memory_metadata.get("retention_years"):
        return MemoryTier.ARCHIVED
    
    # Default: WORKING tier (balanced)
    return MemoryTier.WORKING

# Usage
manager.create_memory(
    content="Important knowledge",
    tier=select_initial_tier(metadata),
    cultural_score=0.9
)
```

### **2. Monitoring Tier Health**

```python
# Check tier utilization
active_stats = manager.get_tier_stats(MemoryTier.ACTIVE)
print(f"Active Tier: {active_stats.utilization:.1%} capacity")
print(f"P99 Latency: {active_stats.p99_latency_ms:.1f}ms")

# Alert on capacity pressure
if active_stats.utilization > 0.90:
    manager.trigger_eviction(
        tier=MemoryTier.ACTIVE,
        target_utilization=0.80
    )

# Monitor promotion/demotion rates
migration_stats = manager.get_migration_stats()
print(f"Promotions/hour: {migration_stats.promotions_per_hour}")
print(f"Demotions/hour: {migration_stats.demotions_per_hour}")
```

### **3. Batch Operations for Efficiency**

```python
# Batch retrieval across tiers
memory_ids = ["id1", "id2", "id3", ...]  # 1000 IDs
memories = manager.retrieve_batch(memory_ids)

# Automatic tier promotion for hot batch
for memory in memories:
    if memory.tier == MemoryTier.WORKING:
        manager.mark_for_promotion(memory.id)

# Batch promotion (executed async)
manager.flush_promotion_queue()
```

### **4. Tier Migration Testing**

```python
# Test tier migration performance
import time

memory_id = manager.create_memory(
    content="Test migration",
    tier=MemoryTier.ACTIVE
)

# Measure demotion time
start = time.time()
manager.demote_memory(memory_id, MemoryTier.WORKING)
print(f"Demotion time: {time.time() - start:.3f}s")

# Measure promotion time
start = time.time()
manager.promote_memory(memory_id, MemoryTier.ACTIVE)
print(f"Promotion time: {time.time() - start:.3f}s")
```

## 🔍 Troubleshooting

### **High ACTIVE Tier Utilization**

```python
# Identify hot memories
hot_memories = manager.list_active_memories(
    sort_by="access_count",
    limit=100
)

# Check for memory leaks
stale_active = manager.list_active_memories(
    last_accessed_before=datetime.now() - timedelta(days=7)
)
print(f"Stale active memories: {len(stale_active)}")

# Force cleanup
manager.cleanup_stale_memories(
    tier=MemoryTier.ACTIVE,
    age_threshold_days=7
)
```

### **Slow WORKING Tier Performance**

```python
# Check index health
index_stats = manager.get_index_stats(MemoryTier.WORKING)
print(f"Index fragmentation: {index_stats.fragmentation:.1%}")

# Rebuild indexes if fragmented
if index_stats.fragmentation > 0.30:
    manager.rebuild_indexes(MemoryTier.WORKING)

# Check disk I/O bottleneck
io_stats = manager.get_io_stats(MemoryTier.WORKING)
print(f"Disk utilization: {io_stats.disk_util:.1%}")
```

### **Archival Retrieval Latency**

```python
# Pre-warm frequently accessed archives
frequent_archives = manager.get_frequent_archives(limit=1000)
manager.prefetch_archives(frequent_archives)

# Use manifest-based batch retrieval
manifest = manager.get_archive_manifest(date_range="2024-Q1")
memories = manager.retrieve_from_manifest(manifest)
```

## 📚 Related Pages

- [[AuMemManager]] - Memory system overview
- [[Quantum-Properties]] - Quantum state management
- [[Memory-API]] - REST API reference
- [[Architecture-Overview]] - System architecture

## 🎓 Next Steps

1. Read [[Quantum-Properties]] for quantum state details
2. Explore [[Memory-API]] for programmatic access
3. Review [[Data-Flow]] for memory system integration
4. Check [[Testing]] for tier migration test patterns
