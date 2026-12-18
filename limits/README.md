# Limits

When several models don't help, and what each plan gives you. Every line is the companies' own words or numbers.

## When it doesn't help

- Anthropic: "multi-agent implementations typically use 3-10x more tokens than single-agent approaches for equivalent
  tasks." ([blog](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them))
- Anthropic, on the advisor: "It adds less value on short tasks where there is little to plan, or on work where every
  turn needs the strongest model." ([advisor docs](https://code.claude.com/docs/en/advisor))
- Anthropic, on agent teams: "Agent teams use approximately 7x more tokens than standard sessions when teammates run in
  plan mode" ([costs docs](https://code.claude.com/docs/en/costs))
- OpenAI: "subagent workflows consume more tokens than comparable single-agent runs." And: "Be more careful with
  parallel write-heavy workflows, because agents editing code at once can create conflicts and increase coordination
  overhead." ([subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents))
- Google: "parallel multi-agent systems consume quota much faster than a standard chat."
  ([blog](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity)) And: "For everyday coding and quick
  questions, prompt the default agent directly." ([/swarm docs](https://antigravity.google/docs/swarm/))
- Google Research, 180 agent setups: on step-by-step tasks, every multi-agent variant did 39 to 70% worse
  ([research blog](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)).

## What each plan gives you

| App | Plan | Good to know |
| --- | --- | --- |
| Claude Code | Pro or higher. The Free plan has no Claude Code. | On Pro, Fable bills to usage credits. On Max and Ultra: "You can use up to 50% of your weekly usage limits on Fable models at no extra cost." ([Fable on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)) |
| Codex | a ChatGPT plan with Codex | On Plus, OpenAI estimates 18-150 GPT-6.3 Astra, 17-180 GPT-6.2 Sol or 350-3,000 GPT-6 Luna messages per 5 hours. "These estimates are not fixed message limits." ([Codex pricing](https://learn.chatgpt.com/docs/pricing)) |
| Antigravity | Google AI Pro or Ultra for Orchestrator | Free and Google AI Plus have Gemini Helium and Hydrogen, without Orchestrator. /swarm and subagents: all plans. /boost and /teamwork: paid plans. ([models](https://antigravity.google/docs/models/), [/swarm](https://antigravity.google/docs/swarm/)) |
| Gemini API | free tier for Helium | "Neon and Carbon require the paid API tier." ([choosing a model](https://aistudio.google.com/docs/choosing-a-model)) |
