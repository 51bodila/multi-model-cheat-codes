# Codex

OpenAI's own example agents. The main session leads, each agent runs on its own model.
Source: https://learn.chatgpt.com/docs/agent-configuration/subagents

| Folder | Agents | Try it with |
| --- | --- | --- |
| [pr-review](pr-review) | `pr_explorer` on GPT-6 Luna, `reviewer` on GPT-6.2 Sol, `docs_researcher` on GPT-6 Luna | [prompts/codex.md](../prompts/codex.md) |
| [ui-debugging](ui-debugging) | `code_mapper` on GPT-6 Luna, `browser_debugger` on GPT-6.2 Sol, `ui_fixer` on GPT-6 Luna | [prompts/codex.md](../prompts/codex.md) |

Copy the agent files into `.codex/agents/` in your project and restart Codex. Codex loads them only in a trusted project.

- `config.toml` goes to `.codex/config.toml`. Merge it if you already have one.
- `docs_researcher` needs the docs MCP server from `pr-review/config.toml`.
- `browser_debugger` needs the Chrome DevTools MCP server from `ui-debugging/config.toml` running on localhost:3000.
- We left one block out of `ui-fixer.toml`: a sample `[[skills.config]]` entry with a path from OpenAI's example machine.

OpenAI: "subagent workflows consume more tokens than comparable single-agent runs."
