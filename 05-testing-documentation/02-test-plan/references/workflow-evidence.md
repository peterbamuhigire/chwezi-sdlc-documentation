# Workflow evidence for algorithm-dependent budgets

Use this procedure when an implementation choice can affect a stated resource
budget or a caller guarantee. The [worked cancellation lookup](../../../docs/kaizen/2026-11-29-practical-algorithm-engineering/02-trial-design.md)
shows a build and query comparison with an open device check.

1. Link the budget and guarantee to the requirement, decision, oracle-first
   case and release decision. Verify each option against the same acceptance
   oracle on the same fixtures before interpreting timing. Where the contract
   allows multiple valid witnesses, verify each witness on its merits. A
   contract violation blocks release.
2. Record build and query time and memory separately where they drive the
   choice. If a design or release decision depends on the user-path budget, compare
   the options through the complete request on the same workload. Include setup, I/O,
   output consumption and recovery where material. Identify scope, units,
   build revision, workload, measurement method and result locator. Leave an
   unavailable full-path result unassessed. One phase cannot clear a whole
   workflow's budget.
3. When a material input, workload or guarantee changes, name which
   requirement, decision, test cases and release evidence to reopen. Retain
   the earlier result with its original scope. Recheck the affected acceptance
   on the proposed revision before extending the release decision.

For a bounded change with no meaningful impact on resource use or output
guarantees, keep the existing acceptance case and exercise its affected
boundary. A benchmark or separate report is unnecessary.
