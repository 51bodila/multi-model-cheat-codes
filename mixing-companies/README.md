# Mixing companies

Official ways only.

| What | How | Source |
| --- | --- | --- |
| Claude inside Antigravity | Orchestrator takes Claude Opus 5.5 as the planner and Claude Sonnet 5.5 as the executor. Needs AI Pro or Ultra | https://antigravity.google/docs/models/ |
| Codex inside Claude Code | OpenAI's own plugin: `/plugin marketplace add openai/codex-plugin-cc`, then follow its README | https://github.com/openai/codex-plugin-cc |

Does a second company's model help as a reviewer? In one small study of 116 coding tasks, Claude reviewing Codex raised the pass rate from 71.6% to 89.7%. Codex reviewing Claude lowered it from 91.4% to 82.8%. The reviewers couldn't run the code. https://arxiv.org/abs/2607.21656
