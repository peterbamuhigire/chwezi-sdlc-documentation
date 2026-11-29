# Validation record

Run these commands from the repository root on 29 November 2026. The
reference host ran CPython 3.13.7 on Windows 11 Pro with a Xeon E5-1620 v4.
The harness uses 1 warm-up and 5 elapsed samples per shape, size and phase.
Each memory observation uses a separate call with Python allocation tracing
enabled. Peak process RSS and target kiosk performance were `NOT_ASSESSED`.

```sh
python -X utf8 docs/kaizen/2026-11-29-practical-algorithm-engineering/cancellation_acceptance.py
python -X utf8 scripts/validate_traceability_evidence.py docs/kaizen/2026-11-29-practical-algorithm-engineering/traceability.json
python -X utf8 scripts/validate_engine.py
python -X utf8 scripts/validate_skill_engine.py --baseline tests/skill-quality-baseline.json
python -X utf8 scripts/source_ingestion_guardrail.py
python -X utf8 scripts/routing_smoke_test.py --min-rank1 83 --lint-fixtures --min-covered 8
python -X utf8 scripts/validate_plugin_packages.py
python -X utf8 scripts/check_portable_paths.py
python -X utf8 scripts/validate_source_register.py --today 2026-11-29 docs/kaizen/2026-11-29-practical-algorithm-engineering/standards-source-register.md
```

- Harness exit 0. A second run of the same tracked script finished in 10.512
  seconds with all six budget cells still passing. [First-run samples,
  limits and observed peaks](cancellation-observed.json).
- A negative-control import replaced indexed answers with all `True` and
  trapped the first call to the timer. The empty-snapshot case raised
  `Wrong membership for ()` without reaching timing.
- Traceability validator exit 0. All 3 requirements link to goal, design
  and test. Two oracles are executable and passed. One requirement has open
  owner decisions and no execution.
- Engine contract and skill validator exit 0. Wave one created a report-only
  test-plan skill size warning, removed in wave two. Seven inherited warnings
  remain. Source-ingestion guard exit 0
  with zero findings. Routing exit 0, 75/75 in the top three, 67/75 first,
  23 owned negatives pass and 3 cross-engine negatives unassessed. The
  metadata proxy cannot substitute for an executed task.
- Package validator exit 0, 160 paths and no errors. The scoped checkout had
  1,392 package entries against a 5,000 ceiling at this check.
- Portable path check exit 1, six pre-existing paths or ceiling findings.
  The README length limit also exits 1 for the same 25 long lines as baseline.
- The new source register passed its three dated checks with zero findings.

| Snapshot entries and shape | Index build min / median / max (ms) | Index query min / median / max (ms) | Scan query min / median / max (ms) | Indexed peak build / query (bytes) |
|---|---:|---:|---:|---:|
| 300 mixed | 0.007 / 0.008 / 0.011 | 0.178 / 0.294 / 0.575 | 4.009 / 4.434 / 21.004 | 10,504 / 8,672 |
| 300 duplicate-heavy misses | 0.007 / 0.007 / 0.007 | 0.173 / 0.179 / 0.184 | 4.764 / 5.957 / 7.041 | 776 / 8,672 |
| 3,000 mixed | 0.073 / 0.076 / 0.078 | 0.135 / 0.141 / 0.162 | 42.114 / 42.218 / 44.841 | 164,104 / 8,672 |
| 3,000 duplicate-heavy misses | 0.047 / 0.049 / 0.051 | 0.158 / 0.171 / 0.183 | 51.757 / 58.056 / 67.535 | 776 / 8,672 |
| 30,000 mixed | 1.769 / 1.817 / 4.078 | 0.126 / 0.183 / 0.261 | 449.883 / 477.514 / 510.867 | 2,621,704 / 8,672 |
| 30,000 duplicate-heavy misses | 0.530 / 0.604 / 3.520 | 0.104 / 0.117 / 0.281 | 532.369 / 566.673 / 698.448 | 776 / 8,672 |

The harness compares exact Boolean results before either timing treatment.
Time is wall-clock elapsed and includes scheduling interference. Memory
measures Python allocations traced during each call, excluding the input
tuples and, for query timing and memory, the already-built index. Independent
full release suite and integration receipts belong to the release workstream.
