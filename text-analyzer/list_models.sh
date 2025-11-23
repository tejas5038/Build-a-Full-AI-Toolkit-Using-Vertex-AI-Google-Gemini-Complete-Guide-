#!/bin/bash

PROJECT_ID="western-net-212505"
LOCATION="us-central1"
PUBLISHER="google"

ACCESS_TOKEN=$(gcloud auth print-access-token)

URL="https://${LOCATION}-aiplatform.googleapis.com/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/${PUBLISHER}/models"

echo "Listing available Gemini models for project: $PROJECT_ID ($LOCATION)"
echo "---------------------------------------------------------------"

curl -s -X GET "$URL" \
    -H "Authorization: Bearer $ACCESS_TOKEN" \
    -H "Content-Type: application/json" | jq -r '.models[].name'
