# multi-model cheat codes

![Claude, Gemini and Codex, four models each, all in one repo](assets/cover.png)

The official ways Anthropic, OpenAI and Google pair a strong "brain" model with cheaper "worker" models in their own
coding agents. Paste one line, and your agent sets itself up using only what the companies' docs say.

## Paste this into Claude Code, Codex or Antigravity

```
Read SETUP.md in github.com/51bodila/multi-model-cheat-codes and set up the official multi-model setup for the app you are running in. Show me the plan first.
```

Your agent works out which app it is in, shows you exactly what it will change, asks once, and tells you how to undo
it. Claude Code asks before it writes to the `.claude` folder: allow it. In Codex, approve the network request when it
asks, so it can read the link.

It doesn't work in the plain claude.ai, ChatGPT or Gemini chat apps. They can read this repo and explain it, but they
can't change their own model setup.

## What you get

| App | Brain | Workers | You need |
| --- | --- | --- | --- |
| Claude Code | Opus 5.5 or Fable 5.2 as the advisor (or Opus in plan mode) | Sonnet 5.5 does the work | Claude Pro or higher, Claude Code 2.1.330+ |
| Codex | your main model: GPT-6.2 Sol or GPT-6.3 Astra | pr_explorer on GPT-6 Luna, reviewer on GPT-6.2 Sol | a ChatGPT plan that includes Codex |
| Antigravity | Gemini Neon plans | Gemini Helium executes | Google AI Pro or Ultra |

Every line comes from the vendors' own docs. Quotes and links: [SOURCES.md](SOURCES.md). The exact steps your agent
follows: [SETUP.md](SETUP.md).

## What the companies say

- **Anthropic:** "pairing a faster main model with a stronger advisor typically costs less than running the stronger
  model throughout." ([advisor docs](https://code.claude.com/docs/en/advisor))
- **OpenAI:** on ChatGPT Plus, OpenAI estimates 350-3,000 GPT-6 Luna messages per 5 hours, against 18-150 for
  GPT-6.3 Astra. "These estimates are not fixed message limits." ([Codex pricing](https://learn.chatgpt.com/docs/pricing))
- **Google:** "On Terminal-Bench 4.1, Orchestrator reached near-Carbon task success rates while, on average,
  consuming 24% less quota and completing 19% faster." (measured with Gemini 4 Carbon and Hydrogen)
  ([Antigravity blog](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity))

## When it doesn't help (their words too)

- Anthropic, on the advisor: "It adds less value on short tasks where there is little to plan".
- Anthropic: "multi-agent implementations typically use 3-10x more tokens than single-agent approaches for equivalent
  tasks." ([blog](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them))
- OpenAI: "subagent workflows consume more tokens than comparable single-agent runs."
  ([subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents))
- Google: "parallel multi-agent systems consume quota much faster than a standard chat."
  ([Antigravity blog](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity))

## Bonus: mixing companies

Antigravity's Orchestrator also takes Claude Opus 5.5 as the planner and Claude Sonnet 5.5 as the executor
([models docs](https://antigravity.google/docs/models/)).

## Undo

Each setup is one settings file, two agent files, or two app settings in your project. [SETUP.md](SETUP.md) lists
exactly what to remove.

---

Checked live on 18 December 2026 in Claude Code (both setups) and Antigravity (Orchestrator). The Codex setup comes
straight from OpenAI's docs. Model names and plans change. If something doesn't match, your agent stops and tells you.

Not affiliated with Anthropic, OpenAI or Google. Claude, Codex and Gemini are their trademarks.
[MIT license](LICENSE).
