# /swarm: a team of agents, with a verifier on another model

Source: [Antigravity /swarm docs](https://antigravity.google/docs/swarm/), checked 19 December 2026.

"The `/swarm` command runs a team of named agents that split your task, work on the pieces at the same time, and
coordinate on one shared message board."

- Plans: "available on **all plans**". "Swarm is in preview. Every worker is its own agent, so a swarm uses quota much
  faster than a single conversation."
- How it works: your conversation becomes the coordinator. It splits the task, gives each named worker a public brief,
  "usually adds a `@verifier` for every two to four workers", and everyone talks on one board. "Idle members wait for
  free."
- Models: "Workers run on the same model as your conversation. To use a different model for one worker or for all of
  them, say so in your prompt, for example, “run the verifier on a different model than the workers.”"

## Google's example prompts

Cross-model coding and verification:

```text
/swarm Add retry with exponential backoff to the HTTP client in pkg/httpclient and the webhook sender in pkg/webhooks. Run the verifier on a different model than the workers, and have it check for race conditions and run go test -race ./....
```

"The coordinator pins the verifier to a second model so a different model audits the changes, confirms that existing
tests weren’t weakened, and runs the race detector."

Parallel work across files:

```text
/swarm Add input validation to the three API handlers in src/routes/users.ts, src/routes/orders.ts, and src/routes/products.ts. Give each handler its own worker, add tests next to each handler, and have a verifier run npm test when they finish.
```

Parallel investigation:

```text
/swarm Find out why our CLI takes four seconds to start. Have three read-only workers investigate module imports, configuration loading, and plugin discovery separately, then combine their findings on the board into a ranked list of fixes.
```

Test repair across packages:

```text
/swarm Run pytest across the repository, group the failing tests by package, assign one worker per broken package to fix the failures without deleting assertions, and have a verifier re-run the full suite.
```

## Watch and steer it

- App: click "Open the Swarm UI" in the coordinator's reply.
- CLI: run `/swarm board`, or press Alt+S. "On macOS, Alt+S works only if your terminal sends Option as Alt (Meta)."
- To talk to one worker in the CLI, start your prompt with `@` and its name, for example
  `@verifier also run the integration tests`.
- "Waiting workers use no tokens, so you don’t need to stop them".
