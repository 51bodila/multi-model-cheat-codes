# Subagents, /boost, /swarm or /teamwork?

Google's own comparison, copied from the [/swarm](https://antigravity.google/docs/swarm/) and
[/boost](https://antigravity.google/docs/boost/) docs, checked 19 December 2026.

"For everyday coding and quick questions, prompt the default agent directly."

|  | Subagents | Boost (`/boost`) | Swarm (`/swarm`) | Teamwork (`/teamwork`) |
| --- | --- | --- | --- | --- |
| **Best for** | Delegating a focused side task, such as codebase research, browser checks, or a test run | Hard bugs, race conditions, algorithms, and tricky refactors that need deep reasoning | Broad tasks that split cleanly across independent files, packages, or investigation tracks | Multi-milestone projects, repository-scale migrations, simulations, and deep research |
| **How agents coordinate** | Each subagent runs in the background and reports back to the agent that started it | An orchestrator runs an iterative pipeline where workers implement, challenge, fix, and re-verify solutions | A coordinator splits the task across named workers and a verifier that talk on one shared message board | A `Sentinel` and `Project Orchestrator` run specialized roles through a milestone plan with review gates |
| **How you start** | Automatic delegation or `@subagent` mention | `/boost <task>` (starts immediately) | `/swarm <task>` (starts immediately) | `/teamwork <goal>`, followed by a scoping interview |
| **Verification** | Parent agent checks the subagent’s reply | Improvement workers try to break prior attempts and run real tests before the orchestrator spot-checks | A dedicated `@verifier` worker reviews diffs and runs tests before sign-off | Independent `Critic`, `Challenger`, `Auditor`, and `Success Auditor` gates verify each milestone |
| **Typical horizon** | Seconds to minutes | Seconds to hours | Minutes to hours | Hours to days |
| **Plan tier** | All plans | Paid plans | All plans | Paid plans |

Google's guidelines:

- "**Use subagents for focused background delegation**: Let your agent delegate a self-contained side task—such as
  codebase research, browser validation, or a test run—while you keep working in the main thread."
- "**Use `/boost` when the problem is hard rather than broad**: Choose `/boost` for root-cause debugging, race
  conditions, algorithmic optimization, or tightly coupled refactors where an initial attempt should be challenged,
  fixed, and verified across multiple rounds."
- "**Use `/swarm` when the task is broad and divides cleanly**: Choose `/swarm` when work splits into independent
  pieces across separate files, packages, test suites, or research questions, and you want named workers and a
  verifier to coordinate on a live message board you can monitor and steer."
- "**Use `/teamwork` for long-horizon, multi-milestone projects**: Choose `/teamwork` when a project spans hours or
  days—such as a repository-wide migration, system simulation, or formal proof—and needs an upfront scoping
  interview, dedicated project directory, and milestone audit gates."

And from the [models docs](https://antigravity.google/docs/models/): "Orchestrator keeps a single agent in your
conversation and hands off between planning and execution within each turn."
