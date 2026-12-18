# Optional rules file

Six lines from the vendors' own files. It is optional because a rules file loads with every request.

To use it, add the block from [AGENTS.md](AGENTS.md) to your project's `AGENTS.md`. Claude Code reads `AGENTS.md` only when there is no `CLAUDE.md`, so if you have a `CLAUDE.md`, add it there.

| Line | Source |
| --- | --- |
| 1 | Anthropic: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices |
| 2, 3 | OpenAI Codex, Apache-2.0: https://github.com/openai/codex/blob/main/codex-rs/core/templates/agents/orchestrator.md |
| 4 | OpenAI: https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra |
| 5, 6 | Google agents-cli, Apache-2.0: https://github.com/google/agents-cli/blob/main/extensions/claude/template/AGENTS.md |

We left out one line from the same OpenAI file, "Prefer multiple sub-agents to parallelize your work", because more agents use more of your limits.
