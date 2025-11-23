#!/bin/bash
set -euo pipefail

LOCATION="us-central1"
PUBLISHER="google"

ACCESS_TOKEN="$(gcloud auth print-access-token)"

URL="https://${LOCATION}-aiplatform.googleapis.com/v1beta1/publishers/${PUBLISHER}/models"

echo "Listing publisher models from: $URL"
echo "---------------------------------------------------------------"

curl -s "$URL" \
  -H "Authorization: Bearer ${ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
| jq -r '.publisherModels[]?.name'
