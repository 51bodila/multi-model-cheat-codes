# Claude Code

Two official ways to let a strong model guide a cheaper one. Pick one.

| Folder | What it does | Source |
| --- | --- | --- |
| [advisor](advisor) | Sonnet does the work and asks Opus at key moments | https://code.claude.com/docs/en/advisor |
| [opusplan](opusplan) | Opus plans, Sonnet does the work | https://code.claude.com/docs/en/model-config |

Copy `settings.local.json` into `.claude/` in your project (merge it if you have one) and start a new session.

- In the advisor setup, `/advisor` with no argument shows the current advisor. The advisor is experimental.
- In opusplan, Opus works only in plan mode. Shift+Tab turns it on.
- `"advisorModel": "fable"` works too. On the Pro plan Fable is paid with extra usage credits.
- Your own agents in `.claude/agents/` can run on another model with a `model:` line: https://code.claude.com/docs/en/sub-agents

Ready agents from Anthropic: the [code-review plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review) gives Haiku, Sonnet and Opus different jobs in one pull request review.

```
claude plugin install code-review@claude-plugins-official
```
