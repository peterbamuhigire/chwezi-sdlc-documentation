# SDLC validation

28 November 2026. Exit codes from the unchanged and candidate checkouts follow. Demo runs used disposable clones.

| Command | Before | Candidate |
|---|---:|---:|
| `python -X utf8 scripts/validate_engine.py` | 0 | 0 |
| `python -X utf8 scripts/validate_skill_engine.py --baseline tests/skill-quality-baseline.json` | 0 | 0 |
| `python -X utf8 scripts/routing_smoke_test.py --min-rank1 83 --lint-fixtures --min-covered 8` | 0 | 0 |
| `python -m engine validate-skills` | 0 | 0 |
| `python -X utf8 scripts/validate_plugin_packages.py` | 1 | 1 |
| `python scripts/check_portable_paths.py` | 1 | 1 |
| `python scripts/check_cross_engine_refs.py` | 0 | 0 |
| `python scripts/check_cross_engine_refs.py --dev-engine-root C:/wamp64/www/chwezi-dev-engine` | 0 | 0 |
| `python scripts/check_standards_currency.py` | 0 | 0 |
| `python scripts/validate_source_register.py` | 0 | 0 |
| `python scripts/validate_source_register.py --today 2026-11-28` | 0 | 0 |
| `python scripts/validate_traceability_evidence.py engine/tests/fixtures/traceability-evidence.json` | 0 | 0 |
| `python scripts/validate_sdd_phase_boundaries.py --feature-dir engine/tests/fixtures/sdd_feature` | 0 | 0 |
| `python scripts/validate_requirements_decision.py engine/tests/fixtures/requirements_decision/reuse.json` | 0 | 0 |
| `python -X utf8 scripts/source_ingestion_guardrail.py` | 0 | 0 |
| `python -X utf8 <portfolio>/scripts/check_token_budget.py . --strict` | 0 | 0 |
| `python -X utf8 .codex/ensure_model_policy.py --runtime codex --check` | 0 | 0 |
| `node hooks/test-destructive-bash-gate.js` | 0 | 0 |
| `node hooks/test-plugin-hook-config.js` | 0 | 0 |
| `node tests/hooks/plan-canvas-pending-hook.test.js` | 0 | 0 |
| `node tests/hooks/plan-canvas-sessions-hook.test.js` | 0 | 0 |
| `node tests/plan-canvas/e2e.test.js` | 0 | 0 |
| `node tests/plan-canvas/markdown.test.js` | 0 | 0 |
| `node tests/plan-canvas/sessions.test.js` | 0 | 0 |
| `node tests/scripts/plan-canvas.test.js` | 0 | 1 |
| `python scripts/seed_demo_project.py` | 0 | 0 |
| `python -m engine validate projects/_demo-hybrid-regulated` | 0 | 0 |
| `python -m engine validate projects/_demo-hybrid-regulated --break-something` | 1 | 1 |
| `python -m pytest` | 1 | 1 |
| `python -m pytest tests -o addopts=` | 0 | 0 |

Clean tracked package check on product commit **0**. In the populated checkout the package file budget and portable-path guard fail both before and after. The kernel had four existing ID-extraction failures and one path-baseline failure, with 530 passing and five skipped. The root suite passed all 47 cases. The plan canvas typing-indicator expiry failed in the batched run and passed all 28 on isolated retry, exit 0. The deliberately broken demo returned the expected exit 1.

### Route token cost

Exact o200k_base counts with LF normalisation. Increased phase-route cost misses the no-growth counter-metric. The reference loads only on a localised manual.

| File | Before | Candidate |
|---|---:|---:|
| AGENTS.md | 6807 | 6807 |
| CLAUDE.md | 11 | 11 |
| README.md | 13080 | 13080 |
| 02-requirements-engineering/waterfall/07-attribute-mapping/SKILL.md | 2055 | 2103 |
| 02-requirements-engineering/waterfall/07-attribute-mapping/logic.prompt | 911 | 990 |
| 05-testing-documentation/02-test-plan/SKILL.md | 3694 | 3755 |
| 05-testing-documentation/02-test-plan/logic.prompt | 425 | 522 |
| 08-end-user-documentation/01-user-manual/SKILL.md | 3226 | 3269 |
| 08-end-user-documentation/01-user-manual/logic.prompt | 354 | 461 |
| 08-end-user-documentation/01-user-manual/references/localised-manual.md | 0 | 616 |
