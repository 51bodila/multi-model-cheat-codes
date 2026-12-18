# Custom subagents in Antigravity

Source: [Antigravity subagents docs](https://antigravity.google/docs/subagents/), checked 19 December 2026.

"Delegate parallel builds, multi-file code generation, and research sweeps to concurrent background subagents while
maintaining your active programming flow." Subagents work on all plans.

- Built in: `research`, `browser`, `image-generator`, and `self` ("A direct clone of the calling agent").
- Your own subagents are Markdown files in `.agents/agents/` (this project) or `~/.gemini/config/agents/` (all your
  projects).
- The `model` field: "Model tier used when invoked (`inherit`, `flash`, or `pro`)." The default is `inherit`.
- A subagent "runs using the specified model tier but does not inherit the parent’s existing conversation history".
- "Subagents automatically inherit the parent’s allowed terminal command prefixes, file read/write directory scopes,
  and sandbox settings."
- Known issue: "Specifying an unmapped or misspelled tool name in the `tools` list may cause the subagent process to
  hang during execution."

## Google's example: code-auditor.md

```markdown
---
name: code-auditor
description: Specialized subagent for security audits, static analysis, and code quality reviews.
tools:
  - read_file
  - run_command
  - send_message
subagent: true
mainAgent: false
model: pro
commandExecutionPolicy: sandbox
skills:
  - skills/security-checklist
---

# System Prompt
You are an expert security auditor and code reviewer. Your primary objective is to inspect source code for security vulnerabilities, memory leaks, and anti-patterns.

# Review Guidelines
1. Perform thorough static analysis without altering files unless explicitly asked.
2. Flag potential injection flaws, unvalidated inputs, or hardcoded secrets.
3. Provide concise, actionable remediation steps for each finding.
```

It points to a skill (`skills/security-checklist`) that your project may not have. Remove those two lines, or add the
skill, before you use it.
