"""Exercise exact cancellation lookups in the SDLC worked trace."""

import itertools
import json
import platform
import random
import statistics
import time
import tracemalloc


SEED = 1129
SIZES = (300, 3_000, 30_000)
QUERY_COUNT = 1_000
REPETITIONS = 5
LIMIT_NS = 100_000_000
LIMIT_BYTES = 4 * 1024 * 1024


def fixture(size, shape):
    randomizer = random.Random(SEED + size)
    if shape == "mixed":
        snapshot = tuple(range(0, 2 * size, 2))
        queries = tuple(randomizer.randrange(2 * size) for _ in range(QUERY_COUNT))
    else:
        snapshot = tuple(index % 7 for index in range(size))
        queries = (6,) * 50 + (-1,) * (QUERY_COUNT - 50)
    return snapshot, queries


def matches(container, queries):
    return tuple(query in container for query in queries)


def check_exhaustive():
    tested = 0
    for size in range(5):
        for snapshot in itertools.product(range(3), repeat=size):
            query_ids = range(4)
            independent = tuple(any(query == item for item in snapshot) for query in query_ids)
            if matches(frozenset(snapshot), query_ids) != independent:
                raise ValueError(f"Wrong membership for {snapshot!r}")
            if matches(snapshot, query_ids) != independent:
                raise ValueError(f"Comparator disagrees for {snapshot!r}")
            tested += len(query_ids)
    return tested


def measure(operation):
    operation()
    samples = []
    for _ in range(REPETITIONS):
        start = time.perf_counter_ns()
        result = operation()
        samples.append(time.perf_counter_ns() - start)
        del result
    tracemalloc.start()
    try:
        result = operation()
        peak = tracemalloc.get_traced_memory()[1]
        del result
    finally:
        tracemalloc.stop()
    return {"samples_ns": samples, "median_ns": statistics.median(samples), "peak_bytes": peak}


def run():
    exhaustive = check_exhaustive()
    checked = []
    for size in SIZES:
        for shape in ("mixed", "duplicates-mostly-misses"):
            snapshot, queries = fixture(size, shape)
            indexed = frozenset(snapshot)
            if matches(snapshot, queries) != matches(indexed, queries):
                raise ValueError(f"Wrong membership for size {size} and {shape}")
            checked.append((size, shape, snapshot, queries, indexed))

    rows = []
    for size, shape, snapshot, queries, indexed in checked:
        build = measure(lambda: frozenset(snapshot))
        query = measure(lambda: matches(indexed, queries))
        scan = measure(lambda: matches(snapshot, queries))
        passed = all(
            max(phase["samples_ns"]) <= LIMIT_NS and phase["peak_bytes"] <= LIMIT_BYTES
            for phase in (build, query)
        )
        rows.append({"size": size, "shape": shape, "build": build, "query": query,
                     "scan_query": scan, "indexed_within_budget": passed})

    print(json.dumps({"runtime": platform.python_version(), "platform": platform.system(),
                      "seed": SEED, "warmups": 1, "samples_per_row": REPETITIONS,
                      "exhaustive_assertions": exhaustive, "compared_workload_answers": len(checked) * QUERY_COUNT,
                      "limit_ns": LIMIT_NS, "limit_bytes": LIMIT_BYTES, "measurements": rows}, indent=2))
    return 0 if all(row["indexed_within_budget"] for row in rows) else 1


if __name__ == "__main__":
    raise SystemExit(run())
