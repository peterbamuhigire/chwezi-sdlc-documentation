# Blinded draft comparison

Model-assessed, not native review. Independent translators saw the same English job and the route for one revision only. A separate reviewer saw anonymous pairs with order randomised for every item. Another session received only target strings and returned English back-translations. Native review is outstanding for French in Rwanda, Kiswahili in Tanzania and Luganda in central Uganda.

| Route and market | Set | Pairs | Blind baseline /100 | Candidate /100 | Missing judgements before / after |
|---|---|---:|---:|---:|---:|
| sdlc-doc · All | tuning | 36 | 94.25 | 95.37 | 0 / 1 |
| sdlc-doc · All | held-out | 9 | 96.83 | 99.21 | 0 / 0 |
| sdlc-doc · fr-RW | tuning | 12 | 98.21 | 98.81 | 0 / 0 |
| sdlc-doc · fr-RW | held-out | 3 | 97.62 | 100.00 | 0 / 0 |
| sdlc-doc · sw-TZ | tuning | 12 | 95.83 | 97.02 | 0 / 0 |
| sdlc-doc · sw-TZ | held-out | 3 | 95.24 | 100.00 | 0 / 0 |
| sdlc-doc · lg-UG | tuning | 12 | 88.69 | 90.28 | 0 / 1 |
| sdlc-doc · lg-UG | held-out | 3 | 97.62 | 97.62 | 0 / 0 |
| All sampled routes · All | tuning | 36 | 94.25 | 95.37 | 0 / 1 |
| All sampled routes · All | held-out | 9 | 96.83 | 99.21 | 0 / 0 |

The frozen model score in the baseline scorecard preceded the edits. The baseline column here comes from the later blinded reviewer. A small positive difference on three held-out items per language does not establish a population effect. A fall or tie on held-out cases supplies no evidence of better draft quality on that sample. The output and both judgements remain available even if a particular phrase was rejected.

- [sdlc-doc side-by-side drafts, located findings and English back-translations](../../../engine/tests/fixtures/translation-trials/2026-11-28-natural-translation-kaizen/doc/comparison.json). The packet selection kept 7 earlier drafts from 45 pairs, prioritising protected tokens, meaning and surface fit.

English source-control comparison: the same immutable English text and context were supplied before and after for every pair. Back-translation is a meaning check only. No human verdict or certification was inferred.
