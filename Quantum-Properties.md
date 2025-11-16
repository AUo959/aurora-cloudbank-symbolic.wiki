# Quantum Properties

Aurora's memory system integrates **quantum-inspired properties** to represent memory states using quantum mechanics principles: magnitude, phase, entanglement, and coherence. These properties enable advanced memory relationships and state management.

## 🌌 Quantum Property Model

```
┌─────────────────────────────────────────────────────────────┐
│                   Memory Record                              │
│  content: "Knowledge data"                                   │
│  metadata: {...}                                            │
└─────────────────┬───────────────────────────────────────────┘
                  │
     ┌────────────▼──────────────┐
     │   Quantum State Vector    │
     │   |ψ⟩ = α|0⟩ + β|1⟩      │
     └──┬─────┬─────┬────┬───────┘
        │     │     │    │
   ┌────▼┐ ┌──▼──┐ ┌▼──┐ ┌▼──────┐
   │Mag. │ │Phase│ │Ent.│ │Coher. │
   │0-1.0│ │0-2π │ │IDs │ │Score  │
   └─────┘ └─────┘ └────┘ └───────┘
```

## 📐 Core Properties

### **1. Magnitude (Amplitude)**

**Definition:** Probability amplitude representing memory importance/activation strength

**Range:** `0.0` to `1.0` (normalized)

**Formula:**
```
magnitude = √(importance² + recency² + frequency²)
normalized_magnitude = magnitude / max_magnitude

Where:
  importance = cultural_score × relevance_weight
  recency = e^(-decay_rate × days_since_access)
  frequency = log(1 + access_count) / log(max_access_count)
```

**Implementation:**

```python
import math
from datetime import datetime, timedelta

def calculate_magnitude(memory_metadata):
    """Calculate quantum magnitude for memory"""
    
    # Component 1: Importance (0-1)
    cultural_score = memory_metadata.get("cultural_score", 0.5)
    relevance_weight = memory_metadata.get("relevance_weight", 1.0)
    importance = cultural_score * relevance_weight
    
    # Component 2: Recency (0-1, exponential decay)
    days_since_access = (
        datetime.now() - memory_metadata.get("last_accessed")
    ).days
    decay_rate = 0.1  # 10% decay per day
    recency = math.exp(-decay_rate * days_since_access)
    
    # Component 3: Frequency (0-1, logarithmic)
    access_count = memory_metadata.get("access_count", 1)
    max_access = 10000  # Normalization constant
    frequency = math.log(1 + access_count) / math.log(1 + max_access)
    
    # Combine components
    raw_magnitude = math.sqrt(
        importance**2 + recency**2 + frequency**2
    )
    
    # Normalize to [0, 1]
    max_magnitude = math.sqrt(3)  # Max possible value
    return raw_magnitude / max_magnitude

# Usage
from modules.aumemmanager import get_memory_manager

manager = get_memory_manager()
memory = manager.retrieve_memory("mem_001")

magnitude = calculate_magnitude({
    "cultural_score": 0.9,
    "relevance_weight": 1.0,
    "last_accessed": memory.last_accessed,
    "access_count": memory.access_count
})

print(f"Memory magnitude: {magnitude:.4f}")
```

### **2. Phase (Quantum Phase Angle)**

**Definition:** Relative state representing memory context/temporal alignment

**Range:** `0` to `2π` radians (0° to 360°)

**Formula:**
```
phase = 2π × (time_in_lifecycle / total_lifecycle)

OR

phase = angle_between(memory_vector, reference_state)
```

**Implementation:**

```python
import math
import numpy as np

def calculate_phase_temporal(memory_metadata):
    """Calculate phase based on temporal lifecycle"""
    
    created_at = memory_metadata.get("created_at")
    last_accessed = memory_metadata.get("last_accessed")
    max_age = timedelta(days=365)  # 1-year lifecycle
    
    current_age = datetime.now() - created_at
    lifecycle_progress = min(current_age / max_age, 1.0)
    
    # Phase evolves from 0 to 2π over lifecycle
    phase = 2 * math.pi * lifecycle_progress
    return phase

def calculate_phase_vector(memory_vector, reference_vector):
    """Calculate phase based on vector alignment"""
    
    # Compute angle between vectors
    dot_product = np.dot(memory_vector, reference_vector)
    magnitudes = np.linalg.norm(memory_vector) * np.linalg.norm(reference_vector)
    
    cos_angle = dot_product / magnitudes
    phase = math.acos(np.clip(cos_angle, -1.0, 1.0))
    
    return phase

# Usage - temporal phase
memory = manager.retrieve_memory("mem_002")
temporal_phase = calculate_phase_temporal({
    "created_at": memory.created_at,
    "last_accessed": memory.last_accessed
})

print(f"Temporal phase: {temporal_phase:.4f} rad ({math.degrees(temporal_phase):.1f}°)")

# Usage - vector phase
memory_embedding = memory.get_embedding()
reference_embedding = manager.get_reference_embedding("knowledge_base")

vector_phase = calculate_phase_vector(memory_embedding, reference_embedding)
print(f"Vector phase: {vector_phase:.4f} rad ({math.degrees(vector_phase):.1f}°)")
```

### **3. Entanglement (Quantum Correlation)**

**Definition:** Linked memory relationships forming correlation networks

**Representation:** Graph of entangled memory IDs with correlation coefficients

**Formula:**
```
entanglement_strength = mutual_information(mem_A, mem_B)

Where:
  mutual_information = H(A) + H(B) - H(A,B)
  H(X) = Shannon entropy of memory X
```

**Implementation:**

```python
from typing import List, Tuple
import numpy as np

class EntanglementNetwork:
    """Manage quantum entanglement between memories"""
    
    def __init__(self, manager):
        self.manager = manager
        self.entanglement_graph = {}  # {mem_id: [(linked_id, strength), ...]}
    
    def create_entanglement(
        self, 
        memory_id_a: str, 
        memory_id_b: str,
        strength: float = None
    ) -> float:
        """Create entanglement link between two memories"""
        
        mem_a = self.manager.retrieve_memory(memory_id_a)
        mem_b = self.manager.retrieve_memory(memory_id_b)
        
        # Auto-calculate strength if not provided
        if strength is None:
            strength = self._calculate_mutual_information(mem_a, mem_b)
        
        # Add bidirectional links
        self._add_link(memory_id_a, memory_id_b, strength)
        self._add_link(memory_id_b, memory_id_a, strength)
        
        return strength
    
    def _calculate_mutual_information(self, mem_a, mem_b) -> float:
        """Calculate mutual information between memories"""
        
        # Get embeddings
        vec_a = np.array(mem_a.get_embedding())
        vec_b = np.array(mem_b.get_embedding())
        
        # Calculate Shannon entropy
        h_a = self._shannon_entropy(vec_a)
        h_b = self._shannon_entropy(vec_b)
        h_ab = self._shannon_entropy(np.concatenate([vec_a, vec_b]))
        
        # Mutual information
        mutual_info = h_a + h_b - h_ab
        
        # Normalize to [0, 1]
        return np.clip(mutual_info / (h_a + h_b), 0.0, 1.0)
    
    def _shannon_entropy(self, vector: np.ndarray) -> float:
        """Calculate Shannon entropy of vector"""
        
        # Normalize to probability distribution
        prob_dist = np.abs(vector) / np.sum(np.abs(vector))
        
        # Remove zeros to avoid log(0)
        prob_dist = prob_dist[prob_dist > 0]
        
        # H(X) = -Σ p(x) log p(x)
        return -np.sum(prob_dist * np.log2(prob_dist))
    
    def _add_link(self, from_id: str, to_id: str, strength: float):
        """Add directed entanglement link"""
        if from_id not in self.entanglement_graph:
            self.entanglement_graph[from_id] = []
        
        # Update or append link
        links = self.entanglement_graph[from_id]
        for i, (linked_id, _) in enumerate(links):
            if linked_id == to_id:
                links[i] = (to_id, strength)
                return
        
        links.append((to_id, strength))
    
    def get_entangled_memories(
        self, 
        memory_id: str, 
        min_strength: float = 0.5
    ) -> List[Tuple[str, float]]:
        """Get all memories entangled with given memory"""
        
        links = self.entanglement_graph.get(memory_id, [])
        return [(mid, s) for mid, s in links if s >= min_strength]
    
    def collapse_entanglement(self, memory_id: str):
        """Collapse entanglement (measurement) - breaks all links"""
        
        # Remove all outgoing links
        if memory_id in self.entanglement_graph:
            del self.entanglement_graph[memory_id]
        
        # Remove all incoming links
        for source_id in list(self.entanglement_graph.keys()):
            self.entanglement_graph[source_id] = [
                (mid, s) for mid, s in self.entanglement_graph[source_id]
                if mid != memory_id
            ]

# Usage
network = EntanglementNetwork(manager)

# Create entanglement between related memories
strength = network.create_entanglement("mem_001", "mem_002")
print(f"Entanglement strength: {strength:.4f}")

# Find entangled memories
entangled = network.get_entangled_memories("mem_001", min_strength=0.7)
print(f"Found {len(entangled)} strongly entangled memories")

# Collapse entanglement (e.g., when deleting memory)
network.collapse_entanglement("mem_001")
```

### **4. Coherence (State Stability)**

**Definition:** Measure of quantum state preservation over time

**Range:** `0.0` to `1.0` (0% to 100% coherent)

**Formula:**
```
coherence(t) = e^(-decoherence_rate × t)

Where:
  decoherence_rate = base_rate × (1 + noise_factor)
  noise_factor = access_variance + tier_instability
```

**Implementation:**

```python
import math
from datetime import datetime, timedelta

class CoherenceTracker:
    """Track and manage quantum coherence for memories"""
    
    def __init__(self):
        self.base_decoherence_rate = 0.05  # 5% per day
        self.last_refresh = {}
    
    def calculate_coherence(
        self, 
        memory_id: str,
        memory_metadata: dict
    ) -> float:
        """Calculate current coherence score"""
        
        # Time since last refresh/access
        last_refresh = self.last_refresh.get(
            memory_id, 
            memory_metadata.get("created_at")
        )
        days_elapsed = (datetime.now() - last_refresh).total_seconds() / 86400
        
        # Calculate noise factors
        access_variance = self._calculate_access_variance(memory_metadata)
        tier_instability = self._calculate_tier_instability(memory_metadata)
        noise_factor = access_variance + tier_instability
        
        # Decoherence rate with noise
        effective_rate = self.base_decoherence_rate * (1 + noise_factor)
        
        # Exponential decay
        coherence = math.exp(-effective_rate * days_elapsed)
        
        return coherence
    
    def _calculate_access_variance(self, metadata: dict) -> float:
        """Calculate variance in access pattern (increases noise)"""
        
        access_history = metadata.get("access_history", [])
        if len(access_history) < 2:
            return 0.0
        
        # Calculate time deltas between accesses
        deltas = [
            (access_history[i+1] - access_history[i]).total_seconds()
            for i in range(len(access_history) - 1)
        ]
        
        # Normalized variance
        mean_delta = sum(deltas) / len(deltas)
        variance = sum((d - mean_delta)**2 for d in deltas) / len(deltas)
        
        # Normalize to [0, 1]
        return min(variance / (mean_delta**2), 1.0)
    
    def _calculate_tier_instability(self, metadata: dict) -> float:
        """Calculate tier migration instability (increases noise)"""
        
        tier_history = metadata.get("tier_history", [])
        if len(tier_history) < 2:
            return 0.0
        
        # Count tier migrations
        migrations = sum(
            1 for i in range(len(tier_history) - 1)
            if tier_history[i] != tier_history[i+1]
        )
        
        # Normalize (more migrations = more instability)
        return min(migrations / 10.0, 1.0)
    
    def refresh_coherence(self, memory_id: str):
        """Refresh coherence to 1.0 (quantum error correction)"""
        self.last_refresh[memory_id] = datetime.now()
    
    def auto_refresh_if_needed(
        self, 
        memory_id: str, 
        current_coherence: float,
        threshold: float = 0.5
    ):
        """Auto-refresh if coherence below threshold"""
        if current_coherence < threshold:
            self.refresh_coherence(memory_id)
            return True
        return False

# Usage
tracker = CoherenceTracker()

memory = manager.retrieve_memory("mem_003")
coherence = tracker.calculate_coherence("mem_003", memory.metadata)

print(f"Current coherence: {coherence:.4f}")

# Auto-refresh if low coherence
if tracker.auto_refresh_if_needed("mem_003", coherence, threshold=0.6):
    print("Coherence refreshed (quantum error correction applied)")
```

## 🔬 Quantum State Vector

**Complete quantum state representation:**

```python
import numpy as np
from dataclasses import dataclass

@dataclass
class QuantumState:
    """Complete quantum state for memory"""
    magnitude: float  # 0.0 to 1.0
    phase: float      # 0 to 2π radians
    entangled_ids: List[str]  # Linked memory IDs
    coherence: float  # 0.0 to 1.0
    
    def to_statevector(self) -> np.ndarray:
        """Convert to quantum state vector |ψ⟩"""
        # |ψ⟩ = magnitude × e^(i×phase) × |basis⟩
        real_part = self.magnitude * np.cos(self.phase)
        imag_part = self.magnitude * np.sin(self.phase)
        return np.array([real_part, imag_part])
    
    def probability(self) -> float:
        """Measurement probability P = |ψ|²"""
        return self.magnitude ** 2
    
    def expectation_value(self, operator: np.ndarray) -> complex:
        """Calculate expectation value ⟨ψ|Ô|ψ⟩"""
        psi = self.to_statevector()
        return np.dot(np.conj(psi), np.dot(operator, psi))

# Create quantum state
state = QuantumState(
    magnitude=0.8,
    phase=math.pi / 4,  # 45°
    entangled_ids=["mem_002", "mem_003"],
    coherence=0.95
)

# Get state vector
psi = state.to_statevector()
print(f"|ψ⟩ = {psi[0]:.4f} + {psi[1]:.4f}i")

# Measurement probability
prob = state.probability()
print(f"P(measurement) = {prob:.4f}")
```

## 🎯 Practical Applications

### **1. Memory Search with Quantum Ranking**

```python
def quantum_search(query_embedding, top_k=10):
    """Search memories using quantum properties for ranking"""
    
    memories = manager.search_semantic(query_embedding, limit=100)
    
    # Rank by quantum score
    scored_memories = []
    for memory in memories:
        # Calculate quantum score
        q_state = QuantumState(
            magnitude=calculate_magnitude(memory.metadata),
            phase=calculate_phase_temporal(memory.metadata),
            entangled_ids=memory.entangled_ids,
            coherence=tracker.calculate_coherence(memory.id, memory.metadata)
        )
        
        # Quantum score = P(measurement) × coherence
        q_score = q_state.probability() * q_state.coherence
        
        scored_memories.append((memory, q_score))
    
    # Sort by quantum score
    scored_memories.sort(key=lambda x: x[1], reverse=True)
    
    return [mem for mem, _ in scored_memories[:top_k]]
```

### **2. Entanglement-Based Recommendation**

```python
def recommend_related_memories(memory_id, max_recommendations=5):
    """Recommend memories using entanglement network"""
    
    # Get directly entangled memories
    entangled = network.get_entangled_memories(memory_id, min_strength=0.6)
    
    # Expand to 2nd-degree entanglement
    expanded = set()
    for linked_id, strength in entangled:
        second_degree = network.get_entangled_memories(linked_id, min_strength=0.5)
        expanded.update(mid for mid, _ in second_degree)
    
    # Remove original memory
    expanded.discard(memory_id)
    
    # Rank by combined entanglement strength
    recommendations = []
    for mem_id in expanded:
        # Calculate path strength
        path_strength = max(
            s for linked_id, s in entangled
            for linked2_id, s2 in network.get_entangled_memories(linked_id)
            if linked2_id == mem_id
        )
        recommendations.append((mem_id, path_strength))
    
    recommendations.sort(key=lambda x: x[1], reverse=True)
    return recommendations[:max_recommendations]
```

### **3. Coherence-Based Refresh Scheduling**

```python
def schedule_coherence_refresh():
    """Schedule quantum error correction for low-coherence memories"""
    
    refresh_queue = []
    
    for memory in manager.list_all_memories():
        coherence = tracker.calculate_coherence(memory.id, memory.metadata)
        
        # Priority = (1 - coherence) × importance
        importance = memory.metadata.get("cultural_score", 0.5)
        priority = (1 - coherence) * importance
        
        if coherence < 0.7:  # Threshold for refresh
            refresh_queue.append((memory.id, priority))
    
    # Sort by priority
    refresh_queue.sort(key=lambda x: x[1], reverse=True)
    
    # Refresh top 100 memories
    for memory_id, _ in refresh_queue[:100]:
        tracker.refresh_coherence(memory_id)
        print(f"Refreshed coherence for {memory_id}")
```

## 📚 Related Pages

- [[Memory-Tiers]] - Tier management and migration
- [[AuMemManager]] - Memory system overview
- [[Memory-API]] - REST API reference
- [[Quantum-Simulator]] - Quantum computing integration

## 🎓 Next Steps

1. Explore [[Entanglement-Networks]] for advanced correlation patterns
2. Review [[Quantum-Forge-v3]] for quantum circuit integration
3. Check [[Memory-API]] for programmatic quantum property access
4. Study [[Adaptive-Resonance]] for system-wide quantum coherence
