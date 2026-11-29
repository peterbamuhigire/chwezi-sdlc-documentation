# Trial source register

Accessed 29 November 2026. The runtime is CPython 3.13.7 and the references
cover the Python 3.13 family. The replay executed on the installed version.
Review these version-scoped measurement assumptions by 13 December 2026 or
when the harness/runtime changes.

| Claim ID | Capability and scope | Primary source | Observed confirmation or limit | Review by |
|---|---|---|---|---|
| C-ALG-CLOCK | Elapsed clock accepts integer nanosecond reads | [Python 3.13 `time`](https://docs.python.org/3.13/library/time.html#time.perf_counter_ns) | Monotonic elapsed samples were observed. Host scheduling can affect duration. | 2026-12-13 |
| C-ALG-MEMBERSHIP | A frozenset supports membership and disallows mutation | [Python 3.13 built-in types](https://docs.python.org/3.13/library/stdtypes.html#set-types-set-frozenset) | Trial checked exact membership on the installed interpreter. Expected and worst-case analysis are separate from sampled durations. | 2026-12-13 |
| C-ALG-MEMORY | `get_traced_memory` reports the peak of traced blocks | [Python 3.13 `tracemalloc`](https://docs.python.org/3.13/library/tracemalloc.html#tracemalloc.get_traced_memory) | Peak traced bytes observed for each phase. Native and process-wide memory were `NOT_ASSESSED`. | 2026-12-13 |
