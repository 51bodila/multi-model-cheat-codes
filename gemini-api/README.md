# Gemini API

Google's own pairing for apps that call the API: a deep model plans on the first turn, and Gemini Helium writes the
code on the second. Source: [Choosing a model](https://aistudio.google.com/docs/choosing-a-model#pair-models),
checked 19 December 2026.

"You don't have to pick one model for your whole app. Because Carbon, Neon, and Helium share the same request schema,
context window, and tools, you can route each step to the model that fits it."

"A common pattern pairs `gemini-4-neon` or `gemini-4-carbon` with `gemini-helium`. Have Carbon or Neon design system
interfaces or isolate a hard bug on the first turn. Then pass `previous_interaction_id` to Helium to write the code
edits, run parallel subagent tasks, and iterate on tests at lower latency and cost."

## Google's code, copied as it is

| File | Language |
| --- | --- |
| [pair_models.py](pair-models/pair_models.py) | Python (`google-genai`) |
| [pair-models.mjs](pair-models/pair-models.mjs) | JavaScript (`@google/genai`) |
| [pair-models.sh](pair-models/pair-models.sh) | REST, with curl and jq |

You need `GEMINI_API_KEY` in your environment. Our check makes sure the files are valid code. We didn't run them,
because Carbon needs a paid key.

## The models, from the same page

| Model | Speed | Thinking levels | Price per 1M tokens (input / output) |
| --- | --- | --- | --- |
| `gemini-4-carbon` | Deliberate | `low`, `medium` (default), `high` | $4.00 / $20.00 |
| `gemini-4-neon` | Moderate | `low`, `medium`, `high` (default), `xhigh` | $3.00 / $15.00 |
| `gemini-helium` | Fast | `minimal`, `low`, `medium`, `high` (default), `xhigh` | $1.50 / $7.50 |
| `gemini-3.5-flash-lite` | Fastest | `minimal` (default), `low`, `medium`, `high` | $0.30 / $2.50 |

- "Helium and Flash-Lite are available on the free and paid API tiers, and free on all plans in Google AI Studio.
  Neon and Carbon require the paid API tier."
- Helium: "Choose it for high-volume workloads, parallel worker subagents, computer use, sharper knowledge work, and
  multimodal document and video pipelines."
- Carbon: "escalate to Carbon when Neon at `high` or `xhigh` thinking gets stuck."
- "Before switching to a larger or smaller model, tune `thinking_level`."

## Good to know

- `previous_interaction_id` keeps the history only. Google: `tools`, `system_instruction` and `generation_config` have
  to be sent again in each call ([Interactions API](https://ai.google.dev/gemini-api/docs/interactions)).
- "If you manage conversation history on the client with the `generateContent` API, return prior model turns and
  thought signatures unchanged when switching models across turns."
