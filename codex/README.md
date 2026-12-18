# Codex

OpenAI's two example agent teams from the Codex subagents docs, as ready files. Each agent file is copied as it is.
Only the comment lines at the top (the source link and where the file goes) are added.

Source: [Codex subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents), checked
19 December 2026.

## pr-review: the default in SETUP.md

| Agent | Model | Effort | Its job, in OpenAI's words |
| --- | --- | --- | --- |
| [pr_explorer](pr-review/pr-explorer.toml) | `gpt-6-luna` | high | "Read-only codebase explorer for gathering evidence before changes are proposed." |
| [reviewer](pr-review/reviewer.toml) | `gpt-6.2-sol` | medium | "PR reviewer focused on correctness, security, and missing tests." |
| [docs_researcher](pr-review/docs-researcher.toml) | `gpt-6-luna` | high | "Documentation specialist that uses the docs MCP server to verify APIs and framework behavior." |

docs_researcher also needs OpenAI's docs MCP server from [config.toml](pr-review/config.toml). SETUP.md installs only
pr_explorer and reviewer, so nothing new connects to the internet unless you add the third one yourself.

OpenAI's prompt for this team:

```text
Review this branch against main. Have pr_explorer map the affected code paths, reviewer find real risks, and docs_researcher verify the framework APIs that the patch relies on.
```

## ui-debugging: for UI bugs

OpenAI: "This pattern is useful for UI regressions, flaky browser flows, or integration bugs that cross application
code and the running product."

| Agent | Model | Effort | Its job, in OpenAI's words |
| --- | --- | --- | --- |
| [code_mapper](ui-debugging/code-mapper.toml) | `gpt-6-luna` | high | "Read-only codebase explorer for locating the relevant frontend and backend code paths." |
| [browser_debugger](ui-debugging/browser-debugger.toml) | `gpt-6.2-sol` | medium | "UI debugger that uses browser tooling to reproduce issues and capture evidence." |
| [ui_fixer](ui-debugging/ui-fixer.toml) | `gpt-6-luna` | high | "Implementation-focused agent for small, targeted fixes after the issue is understood." |

This team needs a browser-tools MCP server running at `http://localhost:3000/mcp`
([config.toml](ui-debugging/config.toml)). OpenAI's ui_fixer example also turns off one skill by a path on their own
machine (`/Users/me/...`). That block is left out here, because the path won't exist on yours.

OpenAI's prompt for this team:

```text
Investigate why the settings modal fails to save. Have browser_debugger reproduce it, code_mapper trace the responsible code path, and ui_fixer implement the smallest fix once the failure mode is clear.
```

More prompts from OpenAI's docs: [prompts/codex.md](../prompts/codex.md).

## Where the files go

OpenAI: "add standalone TOML files under `~/.codex/agents/` for personal agents or `.codex/agents/` for
project-scoped agents." Project settings go in `.codex/config.toml`. Codex protects the `.codex` folder, so it asks
before it writes there. Codex loads a project's `.codex` folder only
after you trust the project ("Trust and continue").

## What OpenAI says about picking models

- "Use Astra for complex investigations that span several services."
- "Use Sol for everyday agents that plan, use tools, and check their work."
- GPT-6 Luna: "Use for fast, narrowly scoped agents handling clear, repeatable, or high-volume work."
- "If you select GPT-6 Luna explicitly, start with `high`."
- "If a custom agent file sets `model` or `model_reasoning_effort`, the value in the file takes precedence."
- "Codex identifies the custom agent by its `name` field."
- "Subagents inherit the parent turn's current sandbox and approval settings ... A custom agent file can't replace
  those settings."

## Settings for the whole team

From the same page, under `[agents]` in your config:

| Field | Purpose, in OpenAI's words |
| --- | --- |
| `agents.max_concurrent_threads_per_session` | "Cap concurrently open spawned-agent threads, excluding the primary." |
| `agents.default_subagent_model` | "Set the default model for spawned agents." |
| `agents.default_subagent_reasoning_effort` | "Set the default reasoning effort for spawned agents." |

## Checked live

19 December 2026, Codex CLI 0.178.0. The line from the main README, pasted in a fresh folder: Codex read SETUP.md and
showed the plan. With both pr-review files in a trusted project, the session logs showed pr_explorer on gpt-6-luna
(high) and reviewer on gpt-6.2-sol (medium).

## Undo

Delete the files you copied into `.codex/agents/` and the lines you added to `.codex/config.toml`.
