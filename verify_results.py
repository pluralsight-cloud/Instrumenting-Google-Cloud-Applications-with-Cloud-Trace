
"""Verify latency and classification consistency after optimization."""

import json
import statistics
from pathlib import Path


EXPECTED = {"CRITICAL": 2, "WARNING": 2, "NORMAL": 1}


def load_json(filename):
    return json.loads(Path(filename).read_text())


def median_latency(filename):
    samples = [float(value) for value in Path(filename).read_text().split()]
    assert len(samples) == 5, f"Expected five samples in {filename}"
    return statistics.median(samples)


baseline_result = load_json("baseline_response.json")
optimized_result = load_json("optimized_response.json")

assert baseline_result["processed"] == 5
assert baseline_result["summary"] == EXPECTED
assert optimized_result["processed"] == 5
assert optimized_result["summary"] == EXPECTED
assert baseline_result["results"] == optimized_result["results"]
assert optimized_result.get("trace_export") == "ok"

baseline = median_latency("baseline_times.txt")
optimized = median_latency("optimized_times.txt")
improvement = 100 * (baseline - optimized) / baseline

print(f"Baseline median: {baseline:.3f}s")
print(f"Optimized median: {optimized:.3f}s")
print(f"Improvement: {improvement:.1f}%")
assert baseline >= 1.5, "Baseline did not reproduce the performance issue"
assert optimized < 1.5, "Optimized latency exceeds the target"
print("PASS: Alert classifications unchanged")
print("PASS: Performance target satisfied")
print("PASS: Cloud Trace export succeeded")
