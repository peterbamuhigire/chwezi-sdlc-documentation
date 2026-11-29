# Baseline, two review waves and final transfer

Original 7ea388cb5dd44bc38d3d8085825069972ee6a670. First candidate 1dfa4a8542226e89846e61158f02bf18b8df7019. Second candidate 62778a732da52903aeeac6f13345d4f23392383a. The reviewer froze the first candidate before revealing the independent challenge and preserved original failed cases when a later repair was made.

| Check | Baseline | Wave one | Wave two and sealed |
|---|---|---|---|
| Valid form vs completed trial | Shape checker exits 0 with one asserted execution and an open owner | Requirements and runbook improve; same structural check still exits 0 | Explicit passing-observation gate accepts the narrow FR-001 packet. Full report fails for FR-002. Mutation of either receipt digest or owner decision fails. |
| Need to operating decision | Existing phases route to requirements, architecture, tests and rollout | Separated label observation and publication dates | Connected BG-001 → FR-001 → ADR-001 → TC-001 → observed chart. Kept unexecuted supervisor trial on the same release trace. |
| Downstream artifact | No paired result for this commission | Guidance requests site mix and a cutoff | Independently regenerated 4,817-byte HTML, blob abfadd9b58125b793e62696322e05bdeca931e0e. Eligible 16/32, missing 1/2. Action visible at 320 CSS pixels. |

The receipt checker verifies the local bytes and matching test disposition. A reviewer separately regenerated the source and compared its Git blob. A machine-readable assertion alone cannot establish an operator actually completed a task. See the [release decision](queue-release.md).

Run from the repository root.

~~~sh
python scripts/validate_traceability_evidence.py docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/checked-requirement.json --observations docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/receipts.json
python scripts/validate_traceability_evidence.py docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/traceability.json --observations docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/receipts.json
~~~

See [runtime and source checks](runtime-and-sources.md) for the fitted model, the deterministic procedures and unmeasured outcomes.


### Rendered handoff

The test lead assembled the release brief with the normal Pandoc pipeline and rendered its DOCX through LibreOffice. The first draft occupied three A4 pages with the decision on page two. The revised brief uses one A4 page, keeps both trace IDs in view and puts the staffed decision directly below the title. Visual inspection checked the whole page. A DOCX text check independently found FR-001, FR-002 and TC-002. The generated binary was a local validation artifact.

To reproduce, place a copy of queue-release.md in a temporary sections directory, run `bash scripts/build-doc.sh <sections-directory> QueueDecision` and render the resulting DOCX. The requirement and receipt remain separate inputs to the trace validator.

## Independent transfer after both readings

Revision `6e4ade1e61209a3de54d169138ee6ca915080284`. The narrow trace and a newly verified local observation each exited 0. The full trace and a fresh open-owner observation each exited 1. A digest-valid receipt from the wrong producer passed the structural check. Independent reconciliation caught its incorrect denominator and held release. The genuine source had 7 resolved of 13 known, 15 eligible and 2 missing at a single site. The action was visible at 320 CSS pixels but failed to identify that site and rounded the chart to 54%. The original presentation case was partial.

The local independent review preserved the original failures, tested commands and input identities. Its SHA-256 is `551a6fe39eb52cd6fe8db35be8902f0245d924169e608cdc1f731d3220ceef8a`. The [validation record](04-validation-record.md) includes the clean-checkout rerun.
