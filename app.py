
"""Incident alert assessment service — learner starter application."""

import logging
import os

from flask import Flask, jsonify, request

import policy_store
from trace_support import RequestTrace

app = Flask(__name__)
app.logger.setLevel(logging.INFO)


@app.get("/")
def home():
    return jsonify(service="incident-alert-assessment", status="ready")


@app.get("/trace-check")
def trace_check():
    """Verify pre-provisioned Cloud Trace write access."""
    trace = RequestTrace(os.environ["PROJECT_ID"])
    with trace.span("probe.write"):
        pass

    try:
        trace.export(root_name="lab.trace_check")
    except Exception as exc:
        app.logger.exception("trace_permission_probe_failed")
        return jsonify(
            trace_write="failed",
            trace_id=trace.trace_id,
            error_type=type(exc).__name__,
        ), 503

    return jsonify(trace_write="ok", trace_id=trace.trace_id)


def classify_event(value, thresholds):
    if value >= thresholds["critical"]:
        return "CRITICAL"
    if value >= thresholds["warning"]:
        return "WARNING"
    return "NORMAL"


@app.post("/assess")
def assess():
    payload = request.get_json(silent=True) or {}
    events = payload.get("events")
    if not isinstance(events, list) or not events:
        return jsonify(error="Provide a nonempty events list"), 400

    results = []
    counts = {"CRITICAL": 0, "WARNING": 0, "NORMAL": 0}

    for event in events:
        try:
            event_id = event["event_id"]
            service = event["service"]
            metric = event["metric"]
            value = float(event["value"])

            if value < 0:
                raise ValueError("Measurement cannot be negative")

            thresholds = policy_store.get_thresholds(metric)
        except (KeyError, TypeError, ValueError):
            return jsonify(error="Invalid event or unsupported metric"), 400

        severity = classify_event(value, thresholds)
        results.append(
            {
                "event_id": event_id,
                "service": service,
                "metric": metric,
                "severity": severity,
            }
        )
        counts[severity] += 1

    return jsonify(results=results, summary=counts, processed=len(results))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "8080")))
