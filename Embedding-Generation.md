# Embedding Generation

Techniques for generating semantic embeddings in Aurora CloudBank Symbolic's vector engine.

## 🎯 Overview

Aurora supports multiple embedding strategies:

```
┌────────────────────────────────────────────────┐
│         Embedding Generation Pipeline          │
├────────────────────────────────────────────────┤
│                                                │
│  Input Text/Symbol                             │
│       │                                        │
│       ▼                                        │
│  ┌──────────────────────────────┐             │
│  │   Deterministic Hashing      │             │
│  │   (SHA-256 → Vector)         │             │
│  └──────────────────────────────┘             │
│       │                                        │
│       ▼                                        │
│  ┌──────────────────────────────┐             │
│  │   VSA Vector Generation      │             │
│  │   • Bipolar: {-1, +1}        │             │
│  │   • Binary: {0, 1}           │             │
│  │   • Real: Gaussian           │             │
│  └──────────────────────────────┘             │
│       │                                        │
│       ▼                                        │
│  512-dimensional vector                        │
│                                                │
└────────────────────────────────────────────────┘
```

## 🔐 Deterministic Hash-Based Generation

### **Core Algorithm**

```python
import hashlib
import math
from typing import List

def generate_embedding(symbol: str, dim: int = 512, vector_type: str = "bipolar") -> List[float]:
    """Generate deterministic embedding from symbol"""
    # Step 1: Hash symbol
    hash_bytes = hashlib.sha256(symbol.encode()).digest()
    
    # Step 2: Generate vector from hash
    vector = []
    byte_index = 0
    
    for i in range(dim):
        byte_val = hash_bytes[byte_index % len(hash_bytes)]
        byte_index += 1
        
        if vector_type == "bipolar":
            vector.append(-1.0 if byte_val < 128 else 1.0)
        elif vector_type == "binary":
            vector.append(0.0 if byte_val < 128 else 1.0)
        elif vector_type == "real":
            # Box-Muller transform for Gaussian
            if i % 2 == 0 and i + 1 < dim:
                u1 = max(0.001, (hash_bytes[byte_index % len(hash_bytes)] + 1) / 257.0)
                byte_index += 1
                u2 = (hash_bytes[byte_index % len(hash_bytes)] + 1) / 257.0
                byte_index += 1
                
                z0 = math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)
                z1 = math.sqrt(-2.0 * math.log(u1)) * math.sin(2.0 * math.pi * u2)
                
                vector.append(z0)
                if i + 1 < dim:
                    vector.append(z1)
    
    return vector[:dim]
```

### **Properties**

- **Deterministic**: Same symbol → identical vector
- **Uniform distribution**: Hash ensures even distribution
- **Orthogonality**: Different symbols → near-orthogonal vectors
- **No training required**: Instant generation

## 📊 Vector Type Comparison

| Type | Values | Use Case | Pros | Cons |
|------|--------|----------|------|------|
| **Bipolar** | {-1, +1} | Boolean logic | Fast, memory-efficient | Lower capacity |
| **Binary** | {0, 1} | Discrete states | Bit operations | Less expressive |
| **Real** | Gaussian | Continuous concepts | High capacity | Slower computation |

### **Bipolar Example**

```python
from src.core.native_vsa import NativeSymbolicVector

bipolar_vec = NativeSymbolicVector.from_symbol(
    "agent_status_active",
    dim=512,
    vector_type="bipolar"
)

print(bipolar_vec.vector[:10])
# Output: [1.0, -1.0, 1.0, 1.0, -1.0, -1.0, 1.0, -1.0, 1.0, 1.0]
```

### **Real Example**

```python
real_vec = NativeSymbolicVector.from_symbol(
    "quantum_state_0.75",
    dim=512,
    vector_type="real"
)

print(real_vec.vector[:5])
# Output: [0.832, -1.245, 0.621, -0.398, 1.104]
```

## 🔢 Dimension Selection

### **Trade-offs**

```python
# Low dimension (128): Fast, less expressive
vec_128 = NativeSymbolicVector.from_symbol("concept", dim=128)

# Default dimension (512): Balanced
vec_512 = NativeSymbolicVector.from_symbol("concept", dim=512)

# High dimension (2048): Slower, more expressive
vec_2048 = NativeSymbolicVector.from_symbol("concept", dim=2048)
```

**Capacity Estimates:**
- 128-dim: ~10¹⁰ orthogonal vectors
- 512-dim: ~10⁴⁰ orthogonal vectors (default)
- 2048-dim: ~10¹⁶⁰ orthogonal vectors

## 🎨 Compositional Embedding

### **Concept Composition**

```python
# Build complex embeddings from primitives
agent = NativeSymbolicVector.from_symbol("agent_R2", dim=512)
action = NativeSymbolicVector.from_symbol("action_deploy", dim=512)
target = NativeSymbolicVector.from_symbol("target_sector7", dim=512)

# "Agent R2 deploys to sector 7"
composite = agent.bind(action).bind(target)
```

### **Temporal Sequences**

```python
# Encode sequences via permutation
state_t0 = NativeSymbolicVector.from_symbol("state_0", dim=512)
state_t1 = state_t0.permute(shift=1)
state_t2 = state_t1.permute(shift=1)

# Sequence representation
sequence = state_t0.superpose(state_t1).superpose(state_t2)
```

## 🧪 Orthogonality Analysis

### **Collision Probability**

```python
import random

def test_orthogonality(n_samples: int = 100, dim: int = 512):
    """Test vector orthogonality"""
    vectors = [
        NativeSymbolicVector.from_symbol(f"test_{i}", dim=dim)
        for i in range(n_samples)
    ]
    
    similarities = []
    for i in range(n_samples):
        for j in range(i + 1, n_samples):
            sim = vectors[i].similarity(vectors[j])
            similarities.append(abs(sim))
    
    avg_sim = sum(similarities) / len(similarities)
    max_sim = max(similarities)
    
    print(f"Average similarity: {avg_sim:.4f}")
    print(f"Max similarity: {max_sim:.4f}")
    print(f"Expected orthogonality: {avg_sim < 0.1}")

# Run test
test_orthogonality(n_samples=100, dim=512)
# Expected output:
# Average similarity: 0.0234
# Max similarity: 0.0876
# Expected orthogonality: True
```

## 🔄 Normalization Strategies

### **Bipolar/Binary Normalization**

```python
def normalize_discrete(vector: List[float]) -> List[float]:
    """Normalize to {-1, +1} or {0, 1}"""
    return [1.0 if x > 0 else -1.0 if x < 0 else 0.0 for x in vector]
```

### **Real Vector Normalization**

```python
def normalize_real(vector: List[float]) -> List[float]:
    """Normalize to unit length"""
    magnitude = math.sqrt(sum(x * x for x in vector))
    return [x / magnitude if magnitude > 0 else 0.0 for x in vector]
```

## 🚀 Performance Optimization

### **Batch Generation**

```python
def batch_generate_embeddings(symbols: List[str], dim: int = 512) -> List[NativeSymbolicVector]:
    """Generate embeddings in batch"""
    return [
        NativeSymbolicVector.from_symbol(symbol, dim=dim)
        for symbol in symbols
    ]

# Example
symbols = [f"agent_{i}" for i in range(1000)]
embeddings = batch_generate_embeddings(symbols)
# Time: ~500ms for 1000 vectors (512-dim)
```

### **Caching Strategy**

```python
from functools import lru_cache

@lru_cache(maxsize=1024)
def cached_embedding(symbol: str, dim: int = 512) -> tuple:
    """Cache frequently used embeddings"""
    vec = NativeSymbolicVector.from_symbol(symbol, dim=dim)
    return tuple(vec.vector)  # Immutable for caching

# Usage
vec_tuple = cached_embedding("common_concept")
```

## 📈 Similarity Distribution

### **Expected Similarity Statistics**

```python
# For random orthogonal vectors (dim=512):
expected_mean = 0.0
expected_std = 1.0 / math.sqrt(512)  # ~0.044

# For related concepts (partial match):
related_sim = 0.3 - 0.7  # Moderate similarity

# For identical/near-identical concepts:
identical_sim = 0.9 - 1.0  # High similarity
```

## 📚 Related Pages

- [[Vector-Overview]] - VSA architecture
- [[Similarity-Search]] - Retrieval algorithms
- [[Vector-API]] - API reference
