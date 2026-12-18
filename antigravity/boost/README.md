# /boost: several agents on one hard problem

Source: [Antigravity /boost docs](https://antigravity.google/docs/boost/), checked 19 December 2026.

"The `/boost` slash command activates an on-demand multi-agent reasoning pipeline designed for challenging software
engineering tasks."

- Plans: "available on **paid plans**".
- First, the orchestrator decides "whether the task requires implementation (`DeepCoder`) or root-cause analysis
  (`DeepInvestigator`)".
- "A first-pass worker explores the codebase, implements a candidate change or traces the root cause, and runs the
  project’s test suite and edge-case checks."
- "Follow-up improvement workers review the original requirements independently, attempt to break or find gaps in the
  prior worker’s output, fix any flaws, and re-run tests."
- At the end, the orchestrator "spot-checks the code changes and test record against every requirement in your
  prompt."
- Google: "Use `/boost` when the problem is hard rather than broad".

## Google's example prompts

```text
/boost Investigate the race condition in the session cache and implement a thread-safe fix with tests.
```

```text
/boost Reproduce and fix the intermittent deadlock in the connection pool during high connection turnover.
```

```text
/boost Trace why HTTP request timeouts spike when batch payload size exceeds 2MB, without modifying code.
```
