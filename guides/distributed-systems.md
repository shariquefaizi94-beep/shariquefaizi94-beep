# Distributed systems: production readiness checklist

A practical field guide for engineers designing event-driven Java services.

## 1. Define correctness first
- Write the business invariant in one sentence: e.g. each payment ID may produce at most one ledger entry.
- Identify which service owns the state and where its transaction ends.
- Document ordering requirements per aggregate, rather than assuming global Kafka ordering.

## 2. Make retries safe
- Use a stable idempotency key and enforce uniqueness in durable storage.
- Commit the consumer offset only after the required side effect is durable.
- For database updates plus event publication, consider a transactional outbox with a relay; consumers still need deduplication.
- Retry transient failures with capped exponential backoff and jitter. Route permanent failures for investigation with a replay plan.

## 3. Design for failure

| Scenario | Test to run | Expected property |
|---|---|---|
| Duplicate event | Deliver the same event twice | One business effect |
| Consumer crash | Kill between commit and acknowledgment | Safe redelivery |
| Broker outage | Temporarily disconnect producers | Backpressure; bounded retries |
| Downstream slowness | Inject latency and timeouts | Bounded concurrency; no cascading failure |
| Schema rollout | Mix old and new producers | Compatibility |

## 4. Observe outcomes
Measure request rate, error rate, duration (including p99), saturation, consumer lag and age of the oldest unprocessed event. Track business success independently of HTTP success. Set SLOs around outcomes users care about.

## 5. Practice recovery
Run replay drills against isolated test infrastructure. Verify ordering, deduplication, reconciliation and rollback. Capture recovery time and recovery-point objectives.

## Explore implementations
[Java backend engineering portfolio](https://github.com/shariquefaizi94-beep/backend-portfolio-projects) · [AssumptionOS](https://github.com/shariquefaizi94-beep/assumption-os)

[Back to profile](../README.md)
