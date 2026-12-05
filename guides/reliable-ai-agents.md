# Reliable AI agents: an engineering checklist

Build AI agents as systems with explicit permissions, observable decisions and measurable outcomes—not just prompts.

## Reference architecture

```mermaid
flowchart TD
 U[Request] --> V[Validate and classify]
 V --> R[Retrieve trusted context]
 R --> M[Model proposes action]
 M --> P{Policy decision}
 P -->|Allowed| E[Execute scoped tool]
 P -->|Approval required| H[Human review]
 P -->|Denied| X[Safe refusal]
 H -->|Approved| E
 H -->|Rejected| X
 E --> A[Audit and evaluate]
 X --> A
```

## Production checklist

| Layer | Recommended guardrail |
|---|---|
| Inputs | Validate schema, redact sensitive data, treat retrieved documents as untrusted |
| Retrieval | Record source identifiers and enforce access filtering |
| Model | Structured outputs validated against an explicit schema |
| Tools | Least privilege, allowlists, timeouts, idempotency keys |
| Actions | Deterministic authorization, human approval for consequential operations |
| Outputs | Check grounding, reject unsupported citations, provide safe fallback |
| Observability | Trace tool decisions, latency, failures and cost without logging secrets |

## Evaluate before release

Construct a held-out evaluation set with normal, ambiguous and adversarial requests. Test unauthorized tool calls, invented citations, prompt injection, PII disclosure and dependency outages. Track task success, groundedness, refusal precision, tool-call correctness, p95 latency and per-task cost. Report sample sizes and distinguish synthetic evaluations from real traffic.

## Failure drills
1. Retrieval returns nothing: request clarification or abstain.
2. A document contains a malicious instruction: treat it as data, not authority.
3. A tool times out: check whether side effects occurred before retrying.
4. The model proposes a restricted operation: policy denies it regardless of model confidence.

## Explore implementations
[ServeWell IT Support Agent proof of concept](https://github.com/shariquefaizi94-beep/servewell-it-support-agent) · [AssumptionOS](https://github.com/shariquefaizi94-beep/assumption-os)

[Back to profile](../README.md)
