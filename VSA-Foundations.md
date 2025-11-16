# VSA Foundations

Vector Symbolic Architecture (VSA) underpins Aurora’s memory and symbolic reasoning. This page summarizes the core math and how it’s used in practice.

## 🧠 What is VSA?

VSA represents symbols as high-dimensional vectors (e.g., 10,000 dims). Core operations let us bind, bundle, and permute vectors to compose structure while remaining noise-tolerant.

- High dimensionality → robustness to noise, graceful degradation
- Superposition → store multiple items in a single vector via bundling
- Holographic representation → partial information still retrieves meaning

## 🔣 Core Operations

### 1) Bundling (Superposition)

Combine similar items:

```python
v_total = v1 + v2 + v3
v_total = normalize(v_total)
```

Use: Combine related facts or merge memories during fusion.

### 2) Binding (Association)

Create associations via element-wise multiplication or circular convolution:

```python
bound = bind(v_role, v_filler)  # e.g., role:subject ⊗ entity:Alice
```

Use: Role-filler bindings, key-value stores, relation encoding.

### 3) Permutation (Structure)

Impose order with a fixed permutation (e.g., circular shift):

```python
v_seq = Π(v1) + Π²(v2) + Π³(v3)  # sequence encoding
```

Use: Sequences, n-grams, chain notation encodings.

## 🪄 Decoding & Cleanup

Retrieve items by similarity search and cleanup memories using an item memory:

```python
candidate = unbind(bound, v_role)
nearest = argmax_cosine(candidate, item_memory)
```

## 🔬 Aurora Implementation

- Dimensionality: 10,000
- Similarity: Cosine similarity
- Cleanup memory: K-nearest lookup with thresholding
- Quantum overlay: magnitude/phase recorded per memory for resonance and entanglement operations

## 🧩 Example: Key-Value Store

```python
# Encode store
store = sum(bind(key[i], value[i]) for i in range(N))

# Query key_j
value_j_hat = unbind(store, key[j])
value_j = cleanup(value_j_hat, item_memory)
```

## ⚙️ Engineering Notes

- Normalize after bundling to keep vector norms bounded
- Use orthogonal-ish random vectors for atomic symbols
- Prefer circular convolution for binding when invertibility is needed

## 📎 References

- [[VectorChain]]
- [[Chain-Topologies]]
- [[AuMemManager]]
- [[Quantum-Properties]]

---

**Next Steps:** Explore [[VectorChain]] for execution patterns and [[Memory-Tiers]] for storage strategies.
