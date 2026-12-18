# Claude Code prompts

From Anthropic's docs, checked 18 and 19 December 2026.

**Sonnet works, Opus advises** ([advisor docs](https://code.claude.com/docs/en/advisor))

```text
/model sonnet
/advisor opus
```

Type `/advisor` alone to see the current advisor.

**Opus plans, Sonnet builds** ([model docs](https://code.claude.com/docs/en/model-config#opusplan-model-setting))

```text
/model opusplan
```

Then press Shift+Tab to enter plan mode. Opus works only there.

**When to use subagents.** Anthropic's sample prompt, for your CLAUDE.md
([prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)):

```text
Use subagents when tasks can run in parallel, require isolated context, or involve
independent workstreams that don't need to share state. For simple tasks, sequential
operations, single-file edits, or tasks where you need to maintain context across steps,
work directly rather than delegating.
```
