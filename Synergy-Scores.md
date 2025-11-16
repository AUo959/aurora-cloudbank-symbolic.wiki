## Synergy Scores

Synergy Scores quantify how well components collaborate to deliver outcomes within SLO targets.

### Dimensions
- Reliability: errors, retries, circuit breaks
- Latency: p50/p95 per hop and end-to-end
- Cost: tokens, compute, backend charges
- Ethics: rule adherence, interventions
- Memory: hit ratio, tier efficiency

### Score Model
- Weighted composite, environment-specific weights
- Penalize tail latency and critical violations more heavily
- Rolling windows with decay to react to fresh data

### Usage
- Prioritize optimizations by score delta
- Track effects of deploys and config changes
- Gate releases if composite score < policy threshold

### Related Pages
- [Metrics Dashboard](Metrics-Dashboard)
- [Dashboard API](Dashboard-API)
- [Synergy Topology](Synergy-Topology)
