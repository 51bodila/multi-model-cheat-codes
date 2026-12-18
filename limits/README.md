# Limits

## When not to use several models

- A small task in one file. One model is cheaper.
- Work where each step depends on the one before. Google Research measured 39 to 70% worse results with several agents on such a task.
- Anthropic: "multi-agent implementations typically use 3-10x more tokens than single-agent approaches for equivalent tasks." https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them

## What each plan gives you

| App | Plan | Good to know |
| --- | --- | --- |
| Claude Code | Pro or higher | Fable is paid with usage credits on Pro, and takes up to half of the weekly limit on Max and Ultra. https://claude.com/pricing |
| Codex | a ChatGPT plan with Codex | On Plus, OpenAI estimates 18-150 GPT-6.3 Astra, 17-180 GPT-6.2 Sol or 350-3,000 GPT-6 Luna messages per 5 hours. "These estimates are not fixed message limits." https://learn.chatgpt.com/docs/pricing |
| Antigravity | AI Pro or Ultra for Orchestrator | Free and AI Plus have Gemini Helium without Orchestrator. https://antigravity.google/docs/models/ |

## When you hit a limit

1. Check what used it: `/usage` in Claude Code, the usage page in Codex settings, `agy usage` in Antigravity.
2. Move simple work to the cheaper model: Haiku, GPT-6 Luna or Gemini Helium.
3. Run fewer agents at once.
