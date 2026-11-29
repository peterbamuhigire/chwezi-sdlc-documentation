# Improvement decisions

| Priority | Observed risk | Owner | Smallest change and countercheck | Stop or rollback |
|---|---|---|---|---|
| P0 | Two entry points selected different inputs and test profile. | Phase 05 test plan | Use the approved source IDs, real project tree and independently observed actual outcome. Pair runtime evidence with the source requirement. | If a generated path is wrong, revert the executable step, keep the previous approved requirement IDs and rerun the ordinary handoff. |
| P1 | Blind drafts missed user participation or dominant action. | Phase 05 plus Design review | Require the task, user context, first information, next action, help and elapsed time in actual cases. Keep automation and participant observations separate. | Use the explicit review hold if a generated row still lacks its dominant action. |

The owner rechecks on 13 December 2026 or earlier if the service, mobile SDK or catalogue changes. The judged result is in the [experiment record](03-experiment-log.md).
