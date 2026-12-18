#!/usr/bin/env bash
# From Google's docs: https://aistudio.google.com/docs/choosing-a-model#pair-models (checked 19 December 2026)
PLAN_ID=$(curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-4-carbon",
    "input": "Identify the race conditions in a Redis-backed distributed lock that renews TTL on a background thread, and outline a safe fix."
  }' | jq -r '.id')

curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"gemini-helium\",
    \"previous_interaction_id\": \"$PLAN_ID\",
    \"input\": \"Write the Python implementation and pytest suite for your proposed fix.\"
  }"
