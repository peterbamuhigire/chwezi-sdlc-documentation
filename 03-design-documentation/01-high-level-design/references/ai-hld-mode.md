# HLD AI Mode (addendum)

For each proposed feature compare a simple baseline with the proposed method on the same users, input and decision. Record which viewpoints apply. A local classifier or ranker needs a model version, representative evaluation, observability, access controls and fallback. External providers, embedding stores and prompts enter the design only when the chosen feature actually uses them. The [AI architecture specification](../../11-ai-architecture-spec/SKILL.md) owns the implementation detail.

For search, separate candidate retrieval from ranking. Measure how often a relevant item is present before ranking, alongside the chosen top-result quality measure. Include a query with no eligible results and an item whose permission changes between retrieval and display.

## Viewpoints by feature

1. **Model Gateway viewpoint** — sole egress for model provider calls; cost meter; content filter; fallback routing; tenant-claim enforcement.
2. **Vector Store viewpoint** — per-tenant or namespaced; embedding model + version; freshness; encryption.
3. **Prompt Registry viewpoint** — versioned, change-controlled, regression-eval-attached.
4. **Eval Harness viewpoint** — production-class system, not a notebook; CI gate + scheduled regression.
5. **Hallucination SLO viewpoint** — factuality / citation / abstention SLIs; auto-rollback triggers.
6. **AI Observability viewpoint** — tokens, latency per model, fallback rate, abstention, citation, judge-LLM score, cost per tenant per feature.
7. **AI Security Boundary viewpoint** — prompt-injection surfaces; tool-execution sandbox; egress allow-list; cross-tenant retrieval prohibition.

## HLD section header pattern when AI Mode is on

```
3.X AI Plane
  3.X.1 Feature-to-Pattern Map
  3.X.2 Model Gateway
  3.X.3 Vector Store
  3.X.4 Prompt Registry
  3.X.5 Eval Harness
  3.X.6 Hallucination SLO Surface
  3.X.7 AI Observability
  3.X.8 AI Security Boundaries
```

For each applicable subsection, summarise the decision and link to the AI Architecture Spec for the detail. Do not duplicate the AI Architecture Spec content here.

## When to fork the doc

If the HLD becomes unwieldy with AI plane content, hold the HLD to a one-page AI summary and move the substance to the AI Architecture Spec. Cross-link both ways.
