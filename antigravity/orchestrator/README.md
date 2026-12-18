# Orchestrator: one model plans, a faster one executes

Google's Orchestrator pairs two models in one conversation: a planner and an executor. Antigravity has no settings
file for it, so this folder is the exact clicks and commands from Google's docs.

Source: [Antigravity models docs](https://antigravity.google/docs/models/), checked 19 December 2026.

## How it works, in Google's words

Orchestrator "pairs two models in a single conversation: a larger **orchestrator (planner) model** plans and reviews
the work, while a faster **executor model** carries out searches, file edits, builds, and tests."

- "The orchestrator model plans." It writes "a concrete implementation plan, including the conditions that should
  trigger re-planning."
- "The executor model does the work."
- "Control returns when something unexpected happens." For example, "a verification step that fails twice".
- "The orchestrator model reviews progress."
- "Orchestrator isn't a router that classifies your prompt upfront and sends the whole request to a single model."

## Your choices (Google AI Pro and Ultra)

| Role | Options |
| --- | --- |
| Orchestrator Model (planner) | Gemini Neon (default), Gemini Carbon, Claude Opus 5.5 |
| Executor Model | Gemini Helium, Gemini Hydrogen (default), Gemini Neon, Claude Sonnet 5.5 |

SETUP.md picks Neon and Helium, because Google's API guide pairs "`gemini-4-neon` or `gemini-4-carbon` with
`gemini-helium`" ([pair models](https://aistudio.google.com/docs/choosing-a-model#pair-models)). The models page says
the same: Orchestrator can "pair a larger planner model (such as Gemini 4 Neon or Gemini Carbon) with Gemini Helium as
the executor model."

## In the app

1. Open Settings, then Models, then Orchestrator Settings.
2. Set Orchestrator Model to Gemini Neon and Executor Model to Gemini Helium.
3. Pick Orchestrator in the model selector under the prompt box.

To change the planner for one conversation only, hover Orchestrator in the model selector.

## In the agy CLI

- Run `/model`, highlight Orchestrator, use Left and Right to choose a Planner, press Tab to choose an Executor
  (v1.5.14 or later), then Enter. "Your choice persists across sessions."
- At startup: `agy --model "Orchestrator (Neon)"`
- Google's headless example: `agy -p "Add input validation to the signup form and run the tests." --model "Orchestrator (Carbon)"`
- `agy models` lists every model name your account can use.
- `/effort` doesn't apply to Orchestrator. Set effort levels inside `/model`.

## Plans

| | Free and Google AI Plus | Google AI Pro | Google AI Ultra | Enterprise |
| --- | --- | --- | --- | --- |
| Orchestrator | no | yes | yes | fixed pair only |

In Gemini Enterprise, "Orchestrator only runs Gemini Carbon (High) as the planner paired with Gemini Hydrogen (High)
as the executor".

## When Google says to use it

"**Orchestrator (recommended default)**: Most day-to-day development, such as feature work, bug fixes, refactoring,
and multi-file debugging". For many agents at once, see [when-to-use.md](../when-to-use.md), [swarm](../swarm/) and
[subagents](../subagents/).

## Google's number

"On Terminal-Bench 4.1, Orchestrator reached near-Carbon task success rates while, on average, consuming 24% less
quota and completing 19% faster." (measured with Gemini 4 Carbon and Hydrogen)
([Antigravity blog](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity))

## Checked live

18 December 2026, agy on Windows: `agy --model "Orchestrator (Neon)"` started and finished a small coding task. The
log doesn't show which executor ran, so check it in Settings.

## Undo

Pick your old model in the model selector, and set Executor Model back to what it was (the default is Gemini
Hydrogen).
