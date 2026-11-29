# Executed validator ledger

Windows, Python 3.13.7, 29 November 2026. Baseline 7ea388cb5dd44bc38d3d8085825069972ee6a670. The table gives observed process exit and elapsed wall seconds. A deliberate rejection has its expected exit in the command row. Tests ran alongside other validation and local reading. Elapsed times describe this host and include contention. A dash means no separate invocation at that stage. This ledger includes failed runs and separate repeat checks.

AGENTS plus README startup inventory, o200k_base: 19,917 baseline and 19,971 retained against 8,000 tokens. The SDLC layout requires a direct count of those files. A skill-size lint and a startup scenario measure different things. Runtime and billing context is recorded [separately](runtime-and-sources.md).

Baseline revisions: 7ea388cb5dd44bc38d3d8085825069972ee6a670.

Final revisions: 62778a732da52903aeeac6f13345d4f23392383a.

Verified revisions: 62778a732da52903aeeac6f13345d4f23392383a.

Repeat revisions: 1aac16bd732f907e010496f3aa0f7afbc7b8351e, 62778a732da52903aeeac6f13345d4f23392383a.

| Check and command | Baseline | First candidate | Retained suite | Cost handoff rerun | Targeted recheck | Isolated repeat | Observation |
|---|---:|---:|---:|---:|---:|---:|---|
| build-decision-doc · `bash scripts/build-doc.sh '<trial-output>/sections' QueueDecision` | — | 0 / 24.51s | — | — | — | — |  |
| build-native-plan · `bash scripts/build-doc.sh '<trial-output>/sections' QueueDecision` | 0 / 48.48s | 0 / 33.19s | — | — | — | — |  |
| check_cross_engine_refs · `python -B -X utf8 scripts/check_cross_engine_refs.py` | 0 / 1.69s | 0 / 5.49s | — | — | — | — | 0 finding(s) |
| check_portable_paths · `python -B -X utf8 scripts/check_portable_paths.py` | 1 / 33.15s | 1 / 61.87s | — | — | — | — | 6 finding(s) |
| check_standards_currency · `python -B -X utf8 scripts/check_standards_currency.py` | 0 / 2.16s | 0 / 7.44s | — | — | — | — | 0 finding(s) |
| demo · `python -B -X utf8 -m engine validate projects/_demo-hybrid-regulated` | 0 / 3.95s | 0 / 8.69s | — | — | — | — |  |
| demo-negative · `python -m engine validate projects/_demo-hybrid-regulated --break-something` | 1 / 3s | 1 / 8.54s | — | — | — | — |  Expected rejection 1. |
| engine · `python -B -X utf8 scripts/validate_engine.py` | 0 / 0.65s | 0 / 2.03s | — | — | — | — |  |
| isolated-shell-controls · `node hooks/test-destructive-bash-gate.js` | — | — | — | — | — | 0 / 18.07s | 61 passed, 61/61 passed |
| kernel · `python -B -X utf8 -m engine validate-skills` | 0 / 15.63s | 0 / 26.83s | — | — | — | — |  |
| model-policy · `python .codex/ensure_model_policy.py --runtime codex --check` | 0 / 2.82s | 0 / 6.56s | — | — | — | — |  |
| observation-tests · `python -m pytest tests/test_recorded_observations.py -o addopts= -q` | — | — | — | — | 0 / 173.4s | — | 1 passed |
| observed-blocked · `python scripts/validate_traceability_evidence.py docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/traceability.json --observations docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/receipts.json` | — | 1 / 3.5s | — | — | — | — |  Expected rejection 1. |
| observed-positive · `python scripts/validate_traceability_evidence.py docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/checked-requirement.json --observations docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/receipts.json` | — | 0 / 4.73s | — | — | — | — |  |
| paired-cross-refs · `python scripts/check_cross_engine_refs.py --dev-engine-root '<trial-output>/chwezi-dev-engine'` | 0 / 14.61s | 0 / 25.41s | — | — | — | — | 0 finding(s) |
| post-study-open-release · `python scripts/validate_traceability_evidence.py docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/traceability.json --observations docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/receipts.json` | — | — | — | — | — | 1 / 0.91s |  Expected rejection 1. |
| post-study-receipt · `python scripts/validate_traceability_evidence.py docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/checked-requirement.json --observations docs/kaizen/2026-11-29-data-science-text-analytics-production-ml/receipts.json` | — | — | — | — | — | 0 / 1.01s |  |
| post-study-unit · `python -m pytest tests/test_recorded_observations.py -o addopts= -q` | — | — | — | — | — | 0 / 3.59s | 1 passed |
| pytest · `python -B -X utf8 -m pytest --cov=engine --cov-fail-under=90 -q` | 1 / 393s | 1 / 643.48s | — | — | — | — | coverage 96.41% |
| requirements · `python -B -X utf8 scripts/validate_requirements_decision.py engine/tests/fixtures/requirements_decision/reuse.json` | 0 / 0.95s | 0 / 1.07s | — | — | — | — |  |
| root-tests · `python -B -m pytest tests -o addopts= -q` | 0 / 116.22s | 0 / 124.78s | — | — | — | — | 48 passed, 8 subtests passed |
| routing · `python -B -X utf8 scripts/routing_smoke_test.py --min-rank1 83 --lint-fixtures --min-covered 8` | 0 / 2.12s | 0 / 4.03s | — | — | — | — | 0 finding(s) |
| sdd · `python -B -X utf8 scripts/validate_sdd_phase_boundaries.py --feature-dir engine/tests/fixtures/sdd_feature` | 0 / 0.61s | 0 / 1.24s | — | — | — | — |  |
| seed · `python -B -X utf8 scripts/seed_demo_project.py` | 0 / 3.18s | 0 / 7.27s | — | — | — | — |  |
| skills · `python -B -X utf8 scripts/validate_skill_engine.py --baseline tests/skill-quality-baseline.json` | 0 / 12.96s | 0 / 12.9s | — | — | — | — |  |
| source_ingestion_guardrail · `python -B -X utf8 scripts/source_ingestion_guardrail.py` | 0 / 3.97s | 0 / 14.28s | — | — | — | — |  |
| test-destructive-bash-gate · `node ./hooks/test-destructive-bash-gate.js` | 1 / 31.66s | 1 / 55.31s | — | — | — | — | 61 passed, 60/61 passed |
| test-plugin-hook-config · `node ./hooks/test-plugin-hook-config.js` | 0 / 0.27s | 0 / 0.45s | — | — | — | — | 7 passed, 7/7 passed |
| tests-hooks-plan-canvas-pending-hook.test.js · `node tests/hooks/plan-canvas-pending-hook.test.js` | 0 / 1.92s | 0 / 2.3s | — | — | — | — |  |
| tests-hooks-plan-canvas-sessions-hook.test.js · `node tests/hooks/plan-canvas-sessions-hook.test.js` | 0 / 7.61s | 0 / 8.1s | — | — | — | — |  |
| tests-plan-canvas-e2e.test.js · `node tests/plan-canvas/e2e.test.js` | 0 / 28.12s | 0 / 31.07s | — | — | — | — |  |
| tests-plan-canvas-markdown.test.js · `node tests/plan-canvas/markdown.test.js` | 0 / 1.05s | 0 / 1.53s | — | — | — | — |  |
| tests-plan-canvas-sessions.test.js · `node tests/plan-canvas/sessions.test.js` | 0 / 1.59s | 0 / 1.35s | — | — | — | — |  |
| tests-scripts-plan-canvas.test.js · `node tests/scripts/plan-canvas.test.js` | 0 / 5.2s | 0 / 5.02s | — | — | — | — |  |
| token-lint · `python '<installed-engines>/chwezi-engine-agents/scripts/check_token_budget.py' --strict .` | 0 / 0.49s | 0 / 0.73s | — | — | — | — | 0 finding(s) |
| trace · `python -B -X utf8 scripts/validate_traceability_evidence.py engine/tests/fixtures/traceability-evidence.json` | 0 / 1.54s | 0 / 4.85s | — | — | — | — |  |
| validate_plugin_packages · `python -B -X utf8 scripts/validate_plugin_packages.py` | 0 / 2.75s | 0 / 18.95s | — | — | — | — |  |
| validate_source_register · `python -B -X utf8 scripts/validate_source_register.py` | 0 / 0.57s | 0 / 1.43s | — | — | — | — | 0 finding(s) |

## Nonzero results and practical scope

- baseline, check_portable_paths, exit 1. machine-path auto-agents/CHANGES.md:86: replace with a portable reference, machine-path auto-agents/README.md:95: replace with a portable reference
- baseline, pytest, exit 1. FAILED engine/tests/test_portable_paths.py::test_committed_baseline_is_loadable_and_live_tree_is_clean
- baseline, test-destructive-bash-gate, exit 1. FAIL — ordinary repository push remains allowed (expected exit 0, got 2)
- final, check_portable_paths, exit 1. machine-path auto-agents/CHANGES.md:86: replace with a portable reference, machine-path auto-agents/README.md:95: replace with a portable reference
- final, pytest, exit 1. FAILED engine/tests/test_portable_paths.py::test_committed_baseline_is_loadable_and_live_tree_is_clean
- final, test-destructive-bash-gate, exit 1. FAIL — ordinary source-to-destination refspec is allowed (expected exit 0, got 2)

Portable-path findings in existing auto-agents files and the destructive-hook fixture came from the pinned original. Kernel coverage is reported separately from these failures. Root tests, traceability controls and document assembly ran in addition to kernel tests.

## Operator presentation retest

The focused Community suite passed 25/25. An independent browser test reproduced all four corrected actions and rate displays at 320 CSS pixels, desktop width and 200% equivalent. The action remained visible without horizontal overflow. Some long site names wrap within words at 320 pixels. Exact counts remain in the accessible table. A representative supervisor and assistive-technology session remain unassessed.

For the default 5,058-byte report, the first 320-pixel Chrome run recorded DOMContentLoaded at 4,896 ms. A repeat across 320, 360 and 1,280 CSS pixels (five new pages per width) measured 14.2–146.9 ms, with the full action in view on all 15. The one-second local budget was exceeded on the initial observation. These timings exclude browser process startup and do not establish production network performance.

## Concurrent main integration

The separate algorithm cycle reached main at `a4311b3b2b42eaadcf6d693c4961000078f3958e`. This cycle integrated it at `60eeb45f4f844cf926964b9209947805f03b8084`. Both README entries and both owners’ task records survived. The algorithm and repair queue traces each passed the normal validator on the integrated checkout. The combined AGENTS.md and README.md measured 20,078 tokens with o200k_base, above the 8,000-token startup target.
