# Reservation recovery decision and acceptance plan

## User need and interaction

REQ-LEND-04 is the trial’s approved requirement. A borrower can find an available tool, reserve it for collection and retrieve the original reference after a lost confirmation. Search leads to item details, the Reserve action and a receipt. The tool name and availability are prominent before reservation. During uncertainty, show the pending intent and a recovery action; show a reference only when it identifies the committed reservation. Focus moves to meaningful status and recovery remains reachable at large text sizes. Separate system Back and assistive navigation trials use each native platform.

| Screen state | First information | Primary action or completion | What the observer records |
|---|---|---|---|
| Available tool | Tool name and availability | Reserve for collection | The borrower identifies the intended tool before submitting. |
| Uncertain result | The request is pending for that tool | Check reservation | The borrower can find recovery without submitting a second request. |
| Recoverable lookup error | The lookup failed and the reservation may still exist | Retry lookup | The error receives focus and the retry remains reachable. |
| Confirmed | Original tool and reservation reference | Completion; Back returns to the catalogue | The borrower can read the reference at the chosen text size and navigate back. |

## ADR-01 — keep confirmation tied to the service record

Persist the attempt before transmission. After lost acknowledgement, reconcile or retry with the same identity. An unkeyed retry can create another loan. A UI-only cache can confirm an uncommitted loan. Keep native interaction in each host. Compare domain rules with the same neutral test vectors before accepting a shared binary. The trial service is a local double. Promoting the design to production additionally requires an authorized backend’s retention, authentication and uniqueness contract.

## Planned tests for REQ-LEND-04

Use two tools, an isolated borrower and a delayed local service. Record the authoritative starting snapshot, build revision, device and environment. Execute each applicable row separately on iOS and Android.

| Case | Action | Required observation |
|---|---|---|
| TC-01 | Open search, select an available item, reserve, return to receipt | Service and screen identify the same borrower, item and reference. Search, Back and recovery remain usable. |
| TC-02 | Commit at the service, drop the reply, end the process, relaunch normally and recover | Original intent survives. One new service record across all attempt keys. Reopened receipt matches that record. Capture process replacement. |
| TC-03 | Recreate just the view or Activity without replacing the process | Correct state is useful control evidence. Leave the process-loss row open until independently executed. |
| TC-04 | Send two different searches or switch the current item; deliver the old completion last | Current results and item remain selected, with no receipt from the old operation. |
| TC-05 | Repeat the acknowledgement and try an unavailable item | Exactly one new matching record for the successful intent and zero for the unavailable intent. |
| TC-06 | Inspect default and large text, accessible order, error focus, and a long label in context | Record the actual surface and assistive technology used. Include a person’s task success, assistance and time if observed. |

Give a first-time borrower this task: find a tool suitable for drilling, reserve it, then recover the reservation after the connection drops. The observer records device, assistive settings, whether the borrower completes each step unaided, actual path, errors, interventions and elapsed time. Repeat with a returning borrower reopening the app. Keep participant identifiers out of the report. The product owner holds this observation open until an authorized participant completes it.

Measure three cold launches and ten local lookups per available instrumented device. Trial budgets are 2.5 s and 500 ms respectively. Record raw samples, measurement boundaries and the range. A missing or failed requirement stays open. For rollback, stop promotion and retain persistent attempt compatibility across installed versions. The engineering owner supplies revision-bound observations. The SDLC owner records expected and actual values, the design owner reviews the rendered journey, and the release owner decides only from observed gates. See the [execution record](native-observations.md) for actual results and the release decision.
