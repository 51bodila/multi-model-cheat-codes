# Gemini API prompts

The two turns of Google's pair-models example
([choosing a model](https://aistudio.google.com/docs/choosing-a-model#pair-models)), checked 19 December 2026. The
full code is in [gemini-api](../gemini-api/).

**Turn 1, to `gemini-4-carbon`:** design the fix.

```text
Identify the race conditions in a Redis-backed distributed lock that renews TTL on a background thread, and outline a safe fix.
```

**Turn 2, to `gemini-helium`, with `previous_interaction_id` from turn 1:** write the code.

```text
Write the Python implementation and pytest suite for your proposed fix.
```
