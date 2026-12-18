# Mixing companies

Official ways only: each one is in a company's own docs or repo.

## Claude inside Antigravity

Google's Orchestrator takes Claude Opus 5.5 as the planner and Claude Sonnet 5.5 as the executor, on Google AI Pro or
Ultra ([models docs](https://antigravity.google/docs/models/)). Same clicks as in
[antigravity/orchestrator](../antigravity/orchestrator/): Settings, Models, Orchestrator Settings.

## Codex inside Claude Code

OpenAI's official plugin, [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc). The steps from its
README, typed in Claude Code:

```text
/plugin marketplace add openai/codex-plugin-cc
/plugin install codex@openai-codex
/reload-plugins
/codex:setup
```

- Then, for example, `/codex:review` or `/codex:adversarial-review`. Other commands: `/codex:rescue`,
  `/codex:transfer`, `/codex:status`, `/codex:result`, `/codex:cancel`.
- It needs a "ChatGPT subscription (incl. Free) or OpenAI API key." and "Node.js 18.18 or later".
- "Usage will contribute to your Codex usage limits."

## Antigravity as a helper for other tools

Google's terms allow "calling it as a tool or subagent from another harness, using the Antigravity CLI in headless
mode" ([terms](https://antigravity.google/terms/)). Google's headless example, from the
[models docs](https://antigravity.google/docs/models/):

```bash
agy -p "Add input validation to the signup form and run the tests." --model "Orchestrator (Carbon)"
```

## A second model as the checker

In Antigravity's /swarm, Google's own example says: "Run the verifier on a different model than the workers"
([swarm](../antigravity/swarm/)).

## Does a second company's model help as a reviewer?

In one small study of 116 coding tasks, Claude reviewing Codex raised the pass rate from 71.6% to 89.7%. Codex
reviewing Claude lowered it from 91.4% to 82.8%. The reviewers couldn't run the code.
([arXiv 2607.21656](https://arxiv.org/abs/2607.21656))
