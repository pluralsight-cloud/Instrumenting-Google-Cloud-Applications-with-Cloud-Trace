
# Incident alert service — Cloud Trace lab starter

This repository supplies the starter application for the Pluralsight lab
**Instrumenting Google Cloud Applications with Cloud Trace**.

## Scenario

An incident alert assessment service running on Cloud Run correctly classifies
five monitoring events but takes longer than the required response-time target.
Learners add custom operation spans, identify the delay through Cloud Trace,
correct the application, and verify the same workload.

## Repository files

- `app.py` — Flask starter application (`/`, `/trace-check`, `/assess`)
- `policy_store.py` — Monitoring policy dependency
- `trace_support.py` — Provided Cloud Trace v2 helper
- `alerts.json` — Fixed five-event workload
- `measure.sh` — Warm-up and five-request median measurement
- `verify_results.py` — Final output and latency verification
- `requirements.txt` — Python dependencies
- `Dockerfile` — Cloud Run image definition
- `README.md` — Repository overview

## Lab constraints

- One Cloud Run service: `incident-alert-api` in `us-east1`
- 1 vCPU, 512 MiB RAM, concurrency 1, maximum one instance
- Exactly three source builds / service revisions
- The lab account does not modify IAM policies or create service accounts
- The Cloud Trace API must be enabled before deployment
- The existing Cloud Run runtime identity must already be authorized to write
  Cloud Trace spans; the learner cannot grant this permission in the sandbox
- The learner must be able to invoke the private service and view traces

## Start

```bash
git clone https://github.com/pluralsight-cloud/Instrumenting-Google-Cloud-Applications-with-Cloud-Trace.git
cd Instrumenting-Google-Cloud-Applications-with-Cloud-Trace
```

Follow the lab guide for environment setup, deployment, code edits, and testing.
The baseline application intentionally lacks custom spans around `/assess`.
Do not publish solution files in this repository.

**Important:** `/trace-check` returns a `trace_write` status. If it returns
`failed`, inspect the Cloud Run service logs before continuing. Enabling the
Cloud Trace API can resolve `SERVICE_DISABLED`; missing runtime permissions
require a sandbox configuration change and cannot be fixed in application code.
