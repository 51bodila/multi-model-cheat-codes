# /teamwork: an agent team for long projects

Source: [Antigravity /teamwork docs](https://antigravity.google/docs/teamwork/), checked 19 December 2026.

"The `/teamwork` command runs a collaborative multi-agent team designed for large software projects, complex
simulations, and deep research tasks."

- Plans: "available on **paid plans**".
- You start with `/teamwork` and your goal, then answer a short scoping interview. The team works in its own project
  folder.
- The roles, in Google's words:
  - "**Sentinel**: The coordinator that takes over once you approve the prompt."
  - "**Project Orchestrator**: A dedicated manager spawned to run the project." It "hands off to a fresh successor
    between milestones to prevent context degradation."
  - "**Explorers**: Read-only research agents"
  - "**Workers**: Implementation agents equipped with terminal and file tools"
  - Review gates: "**Critic**", "**Challenger**", "**Auditor**" and, at the end, the "**Success Auditor**".
- Google: use it "when a project spans hours or days—such as a repository-wide migration, system simulation, or
  formal proof".

## Google's example prompts

```text
/teamwork Migrate our REST API service from Express to Fastify, including full test coverage, TypeScript typing, and benchmark validation.
```

```text
/teamwork Design and implement a cycle-accurate memory controller with lockstep simulation tests.
```
