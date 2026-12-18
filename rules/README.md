# Optional rules file

Six lines for your project's rules file, each one copied from Anthropic, OpenAI or Google. It's optional: a rules
file loads with every request, so it costs a little on every message. SETUP.md asks once, and the default is no.

The file: [AGENTS.md](AGENTS.md)

## Where each line comes from

1. Anthropic, the sample prompt for subagent use in
   [prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).
2. and 3. OpenAI, Codex's own orchestrator prompt,
   [codex-rs/core/templates/agents/orchestrator.md](https://github.com/openai/codex/blob/main/codex-rs/core/templates/agents/orchestrator.md)
   (Apache-2.0). Bold removed in line 2.
4. OpenAI, the [Codex prompting guide](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra).
5. and 6. Google, the template AGENTS.md in
   [google/agents-cli](https://github.com/google/agents-cli/blob/main/extensions/claude/template/AGENTS.md)
   (Apache-2.0).

## Left out on purpose

The same OpenAI file also says "Prefer multiple sub-agents to parallelize your work." We left it out: all three
companies warn that more agents burn more tokens (see [limits](../limits/)).

## Which file it goes in

- Codex reads `AGENTS.md`.
- Antigravity: "You can place an `AGENTS.md` or `GEMINI.md` file—or a `.agents/rules/` directory—in your workspace
  folder and in any parent folder up to the repository root." And: "`AGENTS.md` and `GEMINI.md` don't require
  frontmatter." ([rules docs](https://antigravity.google/docs/rules))
- Claude Code reads `CLAUDE.md`. Anthropic: "By default, Claude reads `AGENTS.md` only when you have no `CLAUDE.md` in
  your working directory or above it." So in Claude Code, add the lines to `CLAUDE.md` if you have one, else to
  `AGENTS.md` (Claude Code 2.1.277 or later). Anthropic also says: "target under 200 lines per CLAUDE.md file."
  ([memory docs](https://code.claude.com/docs/en/memory))

## Official rules files worth reading

- OpenAI Agents SDK: [AGENTS.md](https://github.com/openai/openai-agents-python/blob/main/AGENTS.md) (MIT)
- Google ADK: [AGENTS.md](https://github.com/google/adk-python/blob/main/AGENTS.md) (Apache-2.0)
- Anthropic's Claude Code GitHub Action: [CLAUDE.md](https://github.com/anthropics/claude-code-action/blob/main/CLAUDE.md) (MIT)
