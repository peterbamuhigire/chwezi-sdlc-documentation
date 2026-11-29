# Evidence coverage across ten dimensions

Initial published score **40/100**, with a ceiling of 65. Retained local evidence coverage **80/100**. Two observations per dimension are worth 50 points each. A point requires a demonstrated result. Missing coverage earns zero. These scores summarize the explicitly listed checks, not product or organization-wide maturity.

| Dimension | Two observable checks | Initial /100 | Retained /100 | Evidence and limits |
|---|---|---:|---:|---|
| Product decision | Identify the user and outcome; show an executed result for this commission. | 50 | 100 | Baseline K1–K4 guides, new operator report trace. |
| Architecture and ownership | Distinguish engineering and release owners; keep storage and SLO choices dependent on design. | 50 | 100 | Phase 02/06 now permit lexical and classification-specific gates. |
| Correctness and dependency hygiene | Validate report structure; compare locally hashed passing observations. | 50 | 100 | Both CLI modes exercised with the same packet. |
| Test depth | Test an incomplete release; test a mismatched receipt digest. | 50 | 100 | Baseline human gate and new executable negatives. |
| Security and privacy | Keep synthetic artefacts bounded; verify a production tenant or identity control. | 50 | 50 | Local paths resolved within manifest directory. No production tenant involved. |
| Reliability and capacity | Declare a loading budget; observe a representative user on the intended device and network. | 0 | 50 | Local browser evidence, 40 KiB and 1 s budgets. User and network open. |
| Data integrity and audit | Link requirement and test IDs; show unknown outcomes and reconcile the eligible counts. | 50 | 100 | Schema and independently regenerated HTML receipt. |
| Operator experience | Define a short operator task; demonstrate it with a representative operator. | 0 | 50 | Reported supervisor task is still unexecuted. |
| Build and recovery | Provide a rollback runbook; exercise an actual production rollback. | 50 | 50 | Phase 06 points to local rehearsals only. |
| Documentation and handoff | Name a release owner; preserve the outstanding owner decision beside the passing observation. | 50 | 100 | Whole report fails strict check with unexecuted FR-002. |

For each row, two demonstrated checks are PASS in the listed scope with direct evidence. One of two is partial coverage, and an unexecuted criterion is NOT_ASSESSED. A directly observed wrong decision is FAIL even where a second criterion passes. Confidence is limited to these fixtures and versions. The revision, primary case panels, stop conditions and cap were frozen before implementation. This numerical crosswalk was computed afterwards from the pinned evidence, so it is a retrospective audit and was not a preregistered forecast. See the [experiments](03-experiment-log.md) and [command ledger](04-validation-record.md).
