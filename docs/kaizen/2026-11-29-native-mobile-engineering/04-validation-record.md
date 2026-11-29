# Validator ledger

Windows, 29 November 2026. Each clean snapshot used the tested revision listed below. The raw command transcripts and exit receipts are retained locally. Both suites included their inherited negative controls. A nonzero process exit remains visible even when the same check failed at baseline. Times include concurrent host activity and should not be used to compare implementation speed. Python commands ran in UTF-8 mode. The installed-engine placeholder is the parent of the eleven public catalogue checkouts, and the trial-output placeholder is a temporary evidence directory.

Baseline `16e68daa4237fbbbeef5977f21b0e7b09823a5a8`. Candidate source revisions `8d70ed3e070513a266e243922634656f57184b11`.

| Check and invocation | Baseline exit / seconds | Candidate exit / seconds | Candidate observation |
|---|---:|---:|---|
| build-native-plan · `bash scripts/build-doc.sh '<trial-output>/sections' MobileRecovery` | 0 / 32.79s | 0 / 48.38s |  |
| check_cross_engine_refs · `python -B -X utf8 scripts/check_cross_engine_refs.py` | 0 / 10.64s | 0 / 2.34s | 0 finding(s) |
| check_portable_paths · `python -B -X utf8 scripts/check_portable_paths.py` | 1 / 86.75s | 1 / 41.97s | 5 finding(s) |
| check_standards_currency · `python -B -X utf8 scripts/check_standards_currency.py` | 0 / 4.61s | 0 / 4.92s | 0 finding(s) |
| dedicated-canvas-1 · `node tests/scripts/plan-canvas.test.js` | 0 / 2.86s | 0 / 2.86s |  |
| dedicated-canvas-2 · `node tests/scripts/plan-canvas.test.js` | unrun | 0 / 2.78s |  |
| demo · `python -B -X utf8 -m engine validate projects/_demo-hybrid-regulated` | 0 / 8.56s | 0 / 9.91s |  |
| demo-negative · `python -m engine validate projects/_demo-hybrid-regulated --break-something` | 1 / 7.95s | 1 / 4.42s |  Expected deliberate exit 1. |
| engine · `python -B -X utf8 scripts/validate_engine.py` | 0 / 0.93s | 0 / 1.19s |  |
| kernel · `python -B -X utf8 -m engine validate-skills` | 0 / 24.4s | 0 / 21.61s |  |
| model-policy · `python .codex/ensure_model_policy.py --runtime codex --check` | 0 / 1.46s | 0 / 0.91s |  |
| paired-cross-refs · `python scripts/check_cross_engine_refs.py --dev-engine-root '<trial-output>/chwezi-dev-engine'` | 0 / 7.93s | 0 / 4.59s | 0 finding(s) |
| pytest · `python -B -X utf8 -m pytest --cov=engine --cov-fail-under=90 -q` | 1 / 582.8s | 1 / 403.55s | 530 passed, 5 failed, 5 skipped; coverage 96.36% |
| requirements · `python -B -X utf8 scripts/validate_requirements_decision.py engine/tests/fixtures/requirements_decision/reuse.json` | 0 / 4.13s | 0 / 0.84s |  |
| root-tests · `python -B -m pytest tests -o addopts= -q` | 0 / 166.98s | 0 / 276.35s | 47 passed, 8 subtests passed |
| routing · `python -B -X utf8 scripts/routing_smoke_test.py --min-rank1 83 --lint-fixtures --min-covered 8` | 0 / 4.08s | 0 / 2.21s | 0 finding(s) |
| sdd · `python -B -X utf8 scripts/validate_sdd_phase_boundaries.py --feature-dir engine/tests/fixtures/sdd_feature` | 0 / 0.8s | 0 / 1.47s |  |
| seed · `python -B -X utf8 scripts/seed_demo_project.py` | 0 / 8.62s | 0 / 7.81s |  |
| skills · `python -B -X utf8 scripts/validate_skill_engine.py --baseline tests/skill-quality-baseline.json` | 0 / 22.19s | 0 / 29.07s |  |
| source_ingestion_guardrail · `python -B -X utf8 scripts/source_ingestion_guardrail.py` | 0 / 6.95s | 0 / 7.26s |  |
| test-destructive-bash-gate · `node ./hooks/test-destructive-bash-gate.js` | 1 / 49.81s | 1 / 57.14s | 61 passed, 60/61 passed |
| test-plugin-hook-config · `node ./hooks/test-plugin-hook-config.js` | 0 / 1.37s | 0 / 0.54s | 7 passed, 7/7 passed |
| tests-hooks-plan-canvas-pending-hook.test.js · `node tests/hooks/plan-canvas-pending-hook.test.js` | 0 / 0.94s | 0 / 1.11s |  |
| tests-hooks-plan-canvas-sessions-hook.test.js · `node tests/hooks/plan-canvas-sessions-hook.test.js` | 0 / 4.29s | 0 / 4.52s |  |
| tests-plan-canvas-e2e.test.js · `node tests/plan-canvas/e2e.test.js` | 0 / 16.35s | 0 / 16s |  |
| tests-plan-canvas-markdown.test.js · `node tests/plan-canvas/markdown.test.js` | 0 / 0.7s | 0 / 0.89s |  |
| tests-plan-canvas-sessions.test.js · `node tests/plan-canvas/sessions.test.js` | 0 / 0.83s | 0 / 0.88s |  |
| tests-scripts-plan-canvas.test.js · `node tests/scripts/plan-canvas.test.js` | 0 / 5.71s | 1 / 8.32s |  |
| token-lint · `python '<installed-engines>/chwezi-engine-agents/scripts/check_token_budget.py' --strict .` | 0 / 0.78s | 0 / 0.79s | 0 finding(s) |
| trace · `python -B -X utf8 scripts/validate_traceability_evidence.py engine/tests/fixtures/traceability-evidence.json` | 0 / 2.7s | 0 / 2.57s |  |
| validate_plugin_packages · `python -B -X utf8 scripts/validate_plugin_packages.py` | 0 / 10.28s | 0 / 5.36s |  |
| validate_source_register · `python -B -X utf8 scripts/validate_source_register.py` | 0 / 9.9s | 0 / 1.56s | 0 finding(s) |

The portable-path warnings, four sync-ID tests and Windows destructive-hook fixture failures were already present in the original tree. The source guard, ordinary routing and kernel coverage are independent of those failures. The isolated example DOCX exercises the assembly path with synthetic content.

## Hosted Linux comparison

The workflow on the original and first integrated mobile commits had the identical kernel result, 534 passed, five skipped and one inherited portability-test failure. Both named the same four existing machine-specific references in the managed unattended runner and the same historical ceiling. The independent source-ingestion guard passed on both main revisions. The four additional local Python failures concern Windows sync-ID extraction. [Original hosted kernel](https://github.com/peterbamuhigire/chwezi-sdlc-documentation/actions/runs/46178080319), [mobile hosted kernel](https://github.com/peterbamuhigire/chwezi-sdlc-documentation/actions/runs/46229906389) and [mobile source guard](https://github.com/peterbamuhigire/chwezi-sdlc-documentation/actions/runs/46229906346).
