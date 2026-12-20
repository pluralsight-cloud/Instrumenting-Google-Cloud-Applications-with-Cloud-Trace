
#!/usr/bin/env bash
set -euo pipefail

OUTPUT_FILE="${1:?Usage: ./measure.sh <output-file>}"
: "${SERVICE_URL:?Set SERVICE_URL to the deployed service URL}"
: "${ID_TOKEN:?Set ID_TOKEN using gcloud auth print-identity-token}"

# Warm-up request. It is not included in the measurements.
curl --fail-with-body --silent --show-error --max-time 30 --output /dev/null \
  -H "Authorization: Bearer $ID_TOKEN" \
  -H "Content-Type: application/json" \
  --data-binary @alerts.json \
  "$SERVICE_URL/assess"

: > "$OUTPUT_FILE"

# Record five sequential HTTP response times for the identical workload.
for run in 1 2 3 4 5; do
  curl --fail-with-body --silent --show-error --max-time 30 \
    --output /dev/null --write-out '%{time_total}\n' \
    -H "Authorization: Bearer $ID_TOKEN" \
    -H "Content-Type: application/json" \
    --data-binary @alerts.json \
    "$SERVICE_URL/assess"
done | tee "$OUTPUT_FILE"

python3 - "$OUTPUT_FILE" <<'PYTHON'
import statistics
import sys
from pathlib import Path

samples = [float(line) for line in Path(sys.argv[1]).read_text().split()]
assert len(samples) == 5, "Five valid measurements are required"
median = statistics.median(samples)
print(f"Median response time: {median:.3f} seconds")
print("Latency goal (< 1.5 seconds):", "PASS" if median < 1.5 else "NOT MET")
PYTHON
