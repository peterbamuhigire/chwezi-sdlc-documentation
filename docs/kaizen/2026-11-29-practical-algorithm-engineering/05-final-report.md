# Algorithm performance acceptance

From a normal performance request, the route now links a non-functional
requirement and architecture decision to a correctness oracle, construction
and query measurements, and the release decision. The baseline linked the
requirement but pooled timing and correctness. The [worked cancellation
lookup](02-trial-design.md) shows an executable trace and the remaining
kiosk gate.

| Check | Baseline `7ea388c` | Wave one `dc37d76` | Wave two `ef50c4e` |
|---|---:|---:|---:|
| Authored S-D1 development criterion replay | 5/7 | 7/7 | 7/7 in the worked trace |
| Independent S-C1 challenge | 2/4 | 3/4 | 4/4 |
| Independent held-out S-T1 | 3/4 | `NOT_ASSESSED` | 4/4 |

The challenge and transfer were written replays by the same independent
reviewer. The scoped counts do not measure response time or quality across
models. The final skill stayed below its 20,480-byte report threshold after
moving implementation detail into the worked trace. The [experiment
log](03-experiment-log.md) records the retained and shortened changes.

The trial checked 484 exhaustive and 6,000 performance-fixture membership
answers. All six indexed size/shape cells met their separate resource
budgets twice. The helper, measurement receipt and report commands are in
the [validator ledger](04-validation-record.md). This is a successful
synthetic function test. The kiosk release stays No-Go. The target device,
workflow evidence and process-wide memory remain `NOT_ASSESSED`.

The [re-audit](06-next-cycle.md) names the Phase 05 maintenance owner and
the outstanding product evidence. Final clean validation, integration and
remote publication status are in the release handoff.
