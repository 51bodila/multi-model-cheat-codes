# Gemini API

Gemini 4 Carbon finds the bug and designs the fix, then Gemini Helium writes the code. Google's own example, in three languages.
Source: https://aistudio.google.com/docs/choosing-a-model#pair-models

You need `GEMINI_API_KEY` in your environment. Carbon and Neon need the paid API tier, Helium also has a free one.

`previous_interaction_id` keeps the history only. Google: `tools`, `system_instruction` and `generation_config` have to be sent again in each call. Source: https://ai.google.dev/gemini-api/docs/interactions
