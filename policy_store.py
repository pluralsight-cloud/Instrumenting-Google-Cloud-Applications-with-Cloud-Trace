
"""Monitoring threshold lookup used by the incident alert service."""

import time

POLICIES = {
    "latency_ms": {"warning": 400.0, "critical": 800.0},
    "cpu_pct": {"warning": 75.0, "critical": 90.0},
    "error_rate_pct": {"warning": 2.0, "critical": 5.0},
}


def load_policies():
    """Fetch the latest policy snapshot for monitoring metrics."""
    time.sleep(0.42)  # Simulated reference-data service latency.
    return {
        metric: thresholds.copy()
        for metric, thresholds in POLICIES.items()
    }


def get_thresholds(metric):
    """Return the thresholds associated with one metric."""
    return load_policies()[metric]
