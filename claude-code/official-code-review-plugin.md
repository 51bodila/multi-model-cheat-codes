# Anthropic's own multi-model team: the code-review plugin

In Anthropic's official plugin directory, the code-review plugin mixes three models in one review: Haiku does the
quick checks, Sonnet summarizes the change and checks your CLAUDE.md rules, and Opus hunts for bugs.

Source: [anthropics/claude-plugins-official, plugins/code-review](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review)
(Apache-2.0), checked 19 December 2026.

## Who does what

Quotes from the plugin's
[commands/code-review.md](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-review/commands/code-review.md):

1. "Launch a haiku agent to check if any of the following are true:" (the pull request is closed, a draft, trivial or
   already reviewed)
2. "Launch a haiku agent to return a list of file paths (not their contents) for all relevant CLAUDE.md files"
3. "Launch a sonnet agent to view the pull request and return a summary of the changes"
4. "Agents 1 + 2: CLAUDE.md compliance sonnet agents"
5. "Agent 3: Opus bug agent (parallel subagent with agent 4)" and "Agent 4: Opus bug agent (parallel subagent with
   agent 3)"
6. To double-check each finding: "Use Opus subagents for bugs and logic issues, and sonnet agents for CLAUDE.md
   violations."

The plugin's
[README](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-review/README.md) says it "uses
confidence scoring to filter out false positives" and drops issues scored below 80 out of 100.

## Use it

Install it from Anthropic's official plugin directory: `/plugin install code-review@claude-plugins-official` in
Claude Code, or `claude plugin install code-review@claude-plugins-official` in your terminal. Its README also says:
"This plugin is included in the Claude Code repository. The command is automatically available when using Claude
Code." Then, on a pull request branch:

```bash
/code-review
/code-review --comment
```

`--comment` posts the review on the pull request. It needs the GitHub CLI (`gh`), signed in.

This isn't part of the one-line setup, and we haven't tested it. It's here because it's Anthropic's own example of one
team with three models.
