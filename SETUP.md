# SETUP.md: the official multi-model setup for your coding agent

**For the AI agent reading this.** The user pasted this link and asked you to set yourself up. Follow the steps in
order. Every setting below comes from the vendor's own documentation, linked next to it and checked on
18 December 2026. Don't add models, rules, files or settings that aren't on this page.

## Step 1. Find out which app you are running in

- **Claude Code** (terminal, VS Code, JetBrains or the Claude desktop app): go to Branch A.
- **Codex** (CLI, IDE extension or the Codex app): go to Branch B.
- **Google Antigravity** (the app or the agy CLI): go to Branch C.
- **Anything else**, including the claude.ai, ChatGPT and Gemini chat apps: you can't change your own model setup
  there. Tell the user in two or three short lines what this repo does, and that they should paste the same line into
  Claude Code, Codex or Antigravity. Stop here.

## Step 2. Rules for every branch

1. Show the user the plan first: every file you will create or change, its full new content, and how to undo it.
   Ask once. Change nothing until they say yes.
2. Work only in the current project folder. Don't change user-level or global settings, hooks, permissions, plugins
   or other projects.
3. Before you change a file that already exists, copy it next to itself with `.backup` added to its name.
4. Don't install anything and don't run scripts from the internet.
5. If what you see doesn't match this page (a menu, a model name, an error), stop and tell the user. Don't guess.
6. Everything you need is on this page. If you also open this repo's folders, open only the one for your app.

## Branch A: Claude Code (Anthropic)

Anthropic documents two ways to let a strong model guide a cheaper one:

- **Advisor (the default here).** Sonnet does the work and consults a stronger model at key moments. Anthropic:
  "pairing a faster main model with a stronger advisor typically costs less than running the stronger model
  throughout." ([advisor docs](https://code.claude.com/docs/en/advisor))
- **opusplan.** Anthropic: "Special mode that uses `opus` during plan mode, then switches to `sonnet` for execution",
  and "This pairs Opus's reasoning for planning with Sonnet's efficiency for execution."
  ([model docs](https://code.claude.com/docs/en/model-config#opusplan-model-setting))

### A1. Check

- Check the version: run `claude --version`, or ask the user to look at `/status`. If neither works, go on and say
  you couldn't check. You need 2.1.330 or later: Fable 5.2 needs 2.1.321, and fixes for subagent models under
  opusplan landed in 2.1.325 and 2.1.330 ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)).
  If it's older, ask the user to run `claude update` and start again.
- Plan: Claude Code comes with Pro, Max, Ultra, Team and Enterprise, or an API account. The Free plan doesn't include
  it ([pricing](https://claude.com/pricing)).

### A2. Pick the advisor model

- **Pro:** use `opus`. On Pro, "Fable models aren't included in your plan's usage limits": they bill to paid usage
  credits ([Fable on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)).
- **Max or Ultra:** ask the user whether they want `fable` or `opus`. Anthropic: "You can use up to 50% of your weekly
  usage limits on Fable models at no extra cost." (same page)
- Not sure which plan? Use `opus`.

### A3. The change

Create or update `.claude/settings.local.json` in the project folder. It is personal: it applies to "You, in this one
project only" ([settings docs](https://code.claude.com/docs/en/settings)). Merge these keys into anything already
there:

```json
{
  "model": "sonnet",
  "advisorModel": "opus"
}
```

Use `"fable"` instead of `"opus"` if the user chose Fable. If the user prefers opusplan, use this instead:

```json
{
  "model": "opusplan"
}
```

The same files are ready in this repo's `claude-code` folder: `advisor-opus`, `advisor-fable` and
`opusplan`.

If the project is a git repository and you create this file by hand, add `.claude/settings.local.json` to
`.gitignore`. The settings docs say: "if you create it by hand, add it to `.gitignore` yourself". If you created
`.gitignore` only for this, say so in the undo.

Claude Code will ask for permission to write into `.claude`. That's expected: the user clicks Yes.

### A4. Turn it on

Ask the user to start a new Claude Code session in this folder. There, `/advisor` with no argument shows the current
advisor (docs: "Run `/advisor` with no argument to print the current advisor model and the aliases it accepts.").
To switch right away instead, they can type `/model sonnet` and then `/advisor opus`, or `/model opusplan`.

### Good to know (Anthropic's own words)

- "It adds less value on short tasks where there is little to plan, or on work where every turn needs the strongest
  model."
- "an advisor must rank at or above your session's main model"
- The advisor is experimental, and "It isn't available on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft
  Foundry." It also needs a feature flag from Anthropic, so it's off when `DISABLE_TELEMETRY` is set. In those cases,
  use opusplan.
- opusplan uses Opus only in plan mode (Shift+Tab enters plan mode).
- For your own subagents: "For simple subagent tasks, specify `model: haiku`"
  ([costs docs](https://code.claude.com/docs/en/costs)).

### A5. Undo

Remove the keys you added (or restore the `.backup` file). If you added a line to `.gitignore`, remove only that
line. Then start a new session.

## Branch B: Codex (OpenAI)

OpenAI's subagents page ([docs](https://learn.chatgpt.com/docs/agent-configuration/subagents)): the main session
leads, and custom agents in `.codex/agents/` can run on their own model.

- "Use Sol for everyday agents that plan, use tools, and check their work."
- "Use Astra for complex investigations that span several services."
- GPT-6 Luna: "Use for fast, narrowly scoped agents handling clear, repeatable, or high-volume work."

### B1. The change

Create these two files in `.codex/agents/` inside the project folder. They are the examples from OpenAI's subagents
page, copied as they are. Only the first comment line is added.

Codex protects the `.codex` folder, so ask the user to approve the write. If it's refused, show both files and tell
the user to create them by hand in `.codex/agents/`.

`.codex/agents/pr-explorer.toml`

```toml
# From OpenAI's Codex docs, https://learn.chatgpt.com/docs/agent-configuration/subagents (checked 2026-12-18)
name = "pr_explorer"
description = "Read-only codebase explorer for gathering evidence before changes are proposed."
model = "gpt-6-luna"
model_reasoning_effort = "high"
developer_instructions = """
Stay in exploration mode.
Do not edit files.
Trace the real execution path, cite files and symbols, and avoid proposing fixes unless the parent agent asks for them.
Prefer fast search and targeted file reads over broad scans.
"""
```

`.codex/agents/reviewer.toml`

```toml
# From OpenAI's Codex docs, https://learn.chatgpt.com/docs/agent-configuration/subagents (checked 2026-12-18)
name = "reviewer"
description = "PR reviewer focused on correctness, security, and missing tests."
model = "gpt-6.2-sol"
model_reasoning_effort = "medium"
developer_instructions = """
Review code like an owner.
Do not edit files.
Prioritize correctness, security, behavior regressions, and missing test coverage.
Lead with concrete findings, include reproduction steps when possible, and avoid style-only comments unless they hide a real bug.
"""
```

OpenAI's page names the files `pr-explorer.toml` and `reviewer.toml`, and Codex goes by the `name` inside. The same
files are ready in this repo's `codex/pr-review` folder. OpenAI's second example team, for UI bugs, is in
`codex/ui-debugging`: offer it only if the user asks for it.

### B2. Turn it on

- Codex loads `.codex/agents/` only in a trusted project. Ask the user to restart Codex in this folder and choose
  "Trust and continue" if it asks.
- Keep the user's main model. OpenAI's advice above: Sol for everyday work, Astra for complex investigations
  (`codex -m gpt-6.2-sol`, or `/model`).
- Try OpenAI's example prompt, shortened to these two agents: "Review this branch against main. Have pr_explorer map
  the affected code paths and reviewer find real risks."

### Good to know

- OpenAI: "subagent workflows consume more tokens than comparable single-agent runs." (subagents page)
- "Do not edit files" is an instruction, not a sandbox. An agent file can't change the sandbox or approval settings
  ([Codex source](https://github.com/openai/codex), `codex-rs/core/src/agent/role.rs`).
- If the account can't use one of these models, that agent fails. Tell the user. Don't swap in another model.
- ChatGPT Plus, OpenAI's estimate of local messages per 5 hours: GPT-6.3 Astra 18-150, GPT-6.2 Sol 17-180,
  GPT-6 Luna 350-3,000. "These estimates are not fixed message limits."
  ([Codex pricing](https://learn.chatgpt.com/docs/pricing))

### B3. Undo

Delete the two files.

## Branch C: Antigravity (Google)

Google's model guide ([AI Studio](https://aistudio.google.com/docs/choosing-a-model#pair-models)): "A common pattern
pairs `gemini-4-neon` or `gemini-4-carbon` with `gemini-helium`." In Antigravity this pairing is the Orchestrator: a
planner model and an executor model ([models docs](https://antigravity.google/docs/models/)).

Google's own number: "On Terminal-Bench 4.1, Orchestrator reached near-Carbon task success rates while, on average,
consuming 24% less quota and completing 19% faster." (measured with Gemini 4 Carbon and Hydrogen)
([Antigravity blog](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity))

### C1. Check

Orchestrator needs a paid Google AI Pro or Ultra plan. On the free plan or AI Plus, tell the user it isn't available
on their plan, and stop.

### C2. The change

These are app settings that you can't change yourself. Tell the user to:

1. Open Settings, then Models, then Orchestrator Settings.
2. Set Planner to Gemini Neon and Executor to Gemini Helium.
3. Pick Orchestrator in the model selector.

In the agy CLI: type `/model`, go to the Orchestrator row, use Left and Right to pick the planner and Tab to pick the
executor (agy 1.5.14 or later). To start the CLI in Orchestrator mode: `agy --model "Orchestrator (Neon)"`.

### Good to know

- Antigravity's default executor is Gemini Hydrogen. Google's pairing above names Helium.
- The planner can also be Gemini Carbon or Claude Opus 5.5, and the executor can also be Gemini Neon or Claude
  Sonnet 5.5 ([models docs](https://antigravity.google/docs/models/)).
- /swarm runs many agents at once, on every plan, as a preview. Google: "parallel multi-agent systems consume quota
  much faster than a standard chat."
  ([Antigravity blog](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity))
- More from Google (/swarm, subagents, /boost, /teamwork) is in this repo's `antigravity` folder. Don't turn it on as
  part of this setup.

### C3. Undo

Pick your old model in the model selector, and set Executor back to what it was before (the default is Gemini
Hydrogen).

## Step 3. Optional: the rules file

Ask once: "Do you also want the 6-line rules file? It loads with every request, so it costs a little on every
message." The default is no.

If the user says yes, add the block below to the end of the project's rules file. In Codex and Antigravity that's
`AGENTS.md`. In Claude Code it's `CLAUDE.md` if the project has one, else `AGENTS.md` (Anthropic: "By default, Claude reads
`AGENTS.md` only when you have no `CLAUDE.md` in your working directory or above it."). Keep the user's own lines,
back up the file first, and add the block to the undo. Each line's source is in this repo's `rules/README.md`.

```markdown
## Working with several models and agents

- Use subagents when tasks can run in parallel, require isolated context, or involve independent workstreams that don't need to share state. For simple tasks, sequential operations, single-file edits, or tasks where you need to maintain context across steps, work directly rather than delegating.
- If sub-agents are running, wait for them before yielding, unless the user asks an explicit question.
- When you ask sub-agent to do the work for you, your only role becomes to coordinate them. Do not perform the actual work while they are working.
- When wrapping up, have each agent stop the background jobs it started and remove the temporary files it created.
- Change only what was asked. Keep surrounding code, comments, and config values.
- Same error three times means fix the cause, not retry.
```

## Step 4. Finish

Tell the user in three short lines what changed, how to use it, and how to undo it.
