# Codex prompts

From OpenAI's [subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents), checked
19 December 2026.

OpenAI: "A good subagent prompt should explain how to divide the work, whether Codex should wait for all agents before
continuing, and what summary or output to return."

**Three reviewers at once** (no setup needed)

```text
Review this branch with parallel subagents. Spawn one subagent for security risks, one for test gaps, and one for maintainability. Wait for all three, then summarize the findings by category with file references.
```

**One agent per point** (no setup needed)

```text
I would like to review the following points on the current PR (this branch vs main). Spawn one agent per point, wait for all of them, and summarize the result for each point.
1. Security issue
2. Code quality
3. Bugs
4. Race
5. Test flakiness
6. Maintainability of the code
```

**Pull request review** (needs [codex/pr-review](../codex/pr-review/))

```text
Review this branch against main. Have pr_explorer map the affected code paths, reviewer find real risks, and docs_researcher verify the framework APIs that the patch relies on.
```

**Frontend bug** (needs [codex/ui-debugging](../codex/ui-debugging/))

```text
Investigate why the settings modal fails to save. Have browser_debugger reproduce it, code_mapper trace the responsible code path, and ui_fixer implement the smallest fix once the failure mode is clear.
```
