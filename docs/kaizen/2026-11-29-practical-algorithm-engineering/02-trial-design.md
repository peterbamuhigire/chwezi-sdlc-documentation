# Cancellation lookup from requirement to release

## Phase 02 requirements

**BG-001.** A volunteer needs to tell whether a scanned locker cancellation ID
appears in the current snapshot. A stale or wrong result can send a patron to
a cancelled locker. This example uses original synthetic IDs.

**FR-001.** For each decoded integer ID, return the exact membership answer for
one finite immutable snapshot. Repeated IDs in the snapshot have the same
meaning as one entry. Preserve query order and repeated answers.

**NFR-001.** On the reference engineering host, build an in-memory lookup from
up to 30,000 decoded IDs within 100 ms and answer a warm block of 1,000 queries
within 100 ms. The separate peak Python allocation limit for either phase is
4 MiB, excluding the input data and the already-resident index in the query
measurement. These are synthetic trial thresholds set before measurement.

**NFR-002.** The owner must approve the kiosk device, acceptable end-to-end
time and safe recovery if the snapshot cannot be loaded or is stale. These
decisions remain open. They affect how long a volunteer can wait and what
action they can take when an answer is unavailable.

## Phase 03 design input and Phase 09 decision

**ADR-001.** Trial decision owned by Engineering with SDLC recording the
rationale and consequences. Build an immutable hash set for the current
decoded snapshot. The scan alternative requires no build allocation, is
simple to check and remains the rollback. Use the index only for the approved
fixed-snapshot contract. A change to incremental mutation, ID type, snapshot
freshness or target memory reopens the decision.

An ID belongs to the resulting set exactly when it appeared in the input.
Membership cannot change during the query block. Producing one Boolean per
query in input order preserves multiplicity. Construction consumes the finite
snapshot once. The query loop terminates after the block's 1,000 queries.
For `n` IDs, `d` distinct IDs and `q` queries, the expected hash-based model
is O(n) build time, O(q) query time and O(d) index space plus O(q) output.
Collisions may degrade the time bounds. The scan uses O(nq) comparison time
in the worst case and adds O(q) output. These are analysis results. Fixture
timings sample the observed runtime under the recorded inputs.

The harness consumes already-decoded integer IDs from one valid snapshot.
An application wrapper must stop supplying membership answers while its
snapshot contract is unresolved and obtain an approved recovery rule. Do not
present a stale or absent snapshot as an empty current snapshot.

## Phase 05 acceptance cases

Start with a fixture that can disprove the approved output contract. Include
the changed input shape that challenges the chosen strategy. Ask the owner
to resolve consequential ambiguity such as whether late events revise a
published result. Keep correctness and resource budgets open when the answer
changes the oracle or workload. For applicable reproducible receipts, record
runtime, input sizes and distributions, warm-ups, repetitions and the measured
revision. Compare elapsed time and memory with their respective thresholds.

| Case | Trace | Oracle and method | Observed status |
|---|---|---|---|
| TC-001 | FR-001, ADR-001 | Check all snapshots of lengths 0–4 over IDs 0–2 against IDs 0–3, using direct equality and tuple membership. Compare all timed answers against tuple membership before timing. Stop on a mismatch. | 484 exhaustive and 6,000 fixture answers matched. |
| TC-002 | NFR-001, ADR-001 | Compare 300, 3,000 and 30,000 entries with mixed hits/misses and duplicate-heavy mostly-miss lookups. Seed 1129 plus size for the mixed shape. Require every measured build and warm query sample to be at most 100 ms and the separate traced allocation peaks at most 4 MiB. | 6/6 fixture shapes met both indexed budgets on the engineering host. |
| TC-003 | NFR-002, ADR-001 | On the approved baseline kiosk, start at the scanner view, scan a cancellation ID and observe the exact current result. Inject a stale and an unavailable snapshot and check the owner's recovery rule. | `NOT_ASSESSED`. Target, device time budget and recovery rule await the product owner. |

### Scope the workflow receipt and its reuse

If the choice could change a user-path budget, compare both options on the
same workload through the complete request. Include setup, recovery or I/O
when they affect that path. Record separately which stages and quantities
each result describes, the implementation revision and the result locator.

When a material input, workload or guarantee changes, identify the
requirement, decision, tests and release evidence to reopen. Keep the old
observation as evidence for its original scope. Recheck the affected
acceptance before using it for the changed scope.

## Phase 06 release disposition

**No-Go for kiosk release.** The internal calculation passed its own
correctness and resource checks. The product owner still needs to approve
the TC-003 contract before the kiosk team can run that case. Preserve the
same decision on a missing result or a timeout. Keep a timeout separate from
a complete exact outcome in the receipt. Reopen ADR-001 if the approved
recovery rule requires a different source of truth or input model.

For TC-003 the product designer should make the current decision the first
visible information after the scan. In the unavailable state, lead with the
reason and the approved recovery action. Record focus order and the next
action along the shortest path from scanner to result. Test on the baseline
kiosk with a representative first-time volunteer. Record elapsed time,
steps, errors and assistance. The harness has no screens. These journey,
device and user observations remain `NOT_ASSESSED`.

[Executed validation and raw measurements](04-validation-record.md).
