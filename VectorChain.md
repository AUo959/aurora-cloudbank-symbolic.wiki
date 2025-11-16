## VectorChain

VectorChain organizes symbolic and vector operations into reproducible chains with anchor progression.

### Concepts
- Chain notation: `#START//END//[TAG]`
- Anchors: T1 temporal, SRB spatial-relational
- DLP tags: provenance for chain outputs

### Use Cases
- Deterministic processing pipelines
- Replaying scenarios and experiments
- Integrity-checked exports and audits

### Implementation
- `src/aurora/core/symbolic_engine.py` executes chains
- `NativeDLPTracker` attaches lineage to results
- Optional memory seals via AuMemManager

### Related Pages
- [Chain Topologies](Chain-Topologies)
- [Injection Modes](Injection-Modes)
- [VSA Foundations](VSA-Foundations)
