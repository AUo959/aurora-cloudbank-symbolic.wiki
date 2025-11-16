## PATCHWEAVER

PATCHWEAVER applies safe, auditable changes to live systems using anchor-aware diffs.

### Goals
- Minimize disruption via scoped, reversible patches
- Enforce policy gates and validations pre-apply
- Preserve lineage across rollouts and rollbacks

### Workflow
1. Propose change with context_tag
2. Validate (tests, lint, policies)
3. Apply with seal checkpoints
4. Observe Synergy scores and alerts

### Related Pages
- [AI Safety](AI-Safety)
- [Synergy Scores](Synergy-Scores)
- [Audit Trails](Audit-Trails)
