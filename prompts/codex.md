# Codex prompts

From OpenAI's docs: https://learn.chatgpt.com/docs/agent-configuration/subagents

**Three reviewers at once** (no setup needed)

```
Review this branch with parallel subagents. Spawn one subagent for security risks, one for test gaps, and one for maintainability. Wait for all three, then summarize the findings by category with file references.
```

**Pull request review** (needs [codex/pr-review](../codex/pr-review))

```
Review this branch against main. Have pr_explorer map the affected code paths, reviewer find real risks, and docs_researcher verify the framework APIs that the patch relies on.
```

**Frontend bug** (needs [codex/ui-debugging](../codex/ui-debugging))

```
Investigate why the settings modal fails to save. Have browser_debugger reproduce it, code_mapper trace the responsible code path, and ui_fixer implement the smallest fix once the failure mode is clear.
```
