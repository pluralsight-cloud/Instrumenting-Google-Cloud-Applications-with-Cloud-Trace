# Incident alert service — Cloud Trace lab starter

This repository supplies the **starter application** for the Pluralsight lab **Instrumenting Google Cloud Applications with Cloud Trace**.

## Scenario

An incident alert assessment service deployed to Cloud Run classifies five monitoring events correctly, but its response time exceeds the lab requirement. The learner will investigate performance by adding custom application tracing, interpreting Cloud Trace evidence, and implementing a targeted code change.

## Included files

- `app.py` — original Flask application with `/assess` and `/trace-check` endpoints
- `policy_store.py` — simulated monitoring policy dependency
- `trace_support.py` — provided Cloud Trace write helper (not an instrumentation exercise)
- `alerts.json` — unchanged five-event test workload
- `measure.sh` — warm-up and five-request median latency measurement
- `verify_results.py` — final correctness and performance checks
- `Dockerfile`, `requirements.txt` — Cloud Run application build
- `.gcloudignore`, `.gitignore` — exclude local test artifacts

## Lab environment

- One Cloud Run service, 1 vCPU, 512 MiB memory, region `us-east1`
- Three Cloud Build source builds: initial, instrumented, optimized
- Default runtime service identity with Cloud Trace write permissions **pre-provisioned**
- Cloud Trace API enabled, and Cloud Trace viewing plus Cloud Run invocation allowed
- No IAM modifications by learners

## Starting the lab

Clone the official Pluralsight repository supplied in the lab guide, then follow the guided lab steps for deployment and diagnosis. The baseline application intentionally does **not** contain custom spans for the `/assess` request. Do not copy instructor solutions into this repository.

The `GET /trace-check` endpoint verifies Cloud Trace write access separately from the learner's instrumentation work.
