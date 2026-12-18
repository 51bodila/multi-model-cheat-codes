# Antigravity

Google's ways to run more than one model or agent in Antigravity, from Google's own docs (checked 19 December 2026).

| Folder | What it does | Plans |
| --- | --- | --- |
| [orchestrator](orchestrator/) | One model plans, a faster one executes. This is the setup SETUP.md turns on. | Google AI Pro, Ultra |
| [swarm](swarm/) | Named workers split a task and a verifier checks them, even on another model | all plans (preview) |
| [subagents](subagents/) | Side tasks in the background, each subagent on its own model tier | all plans |
| [boost](boost/) | One hard problem, attacked and re-checked over several rounds | paid plans |
| [teamwork](teamwork/) | Projects that take hours or days, with review gates | paid plans |
| [when-to-use.md](when-to-use.md) | Google's own table: which one for which task | |

Google: "For everyday coding and quick questions, prompt the default agent directly."
