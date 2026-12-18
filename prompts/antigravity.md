# Antigravity prompts

From Google's [/swarm](https://antigravity.google/docs/swarm/), [/boost](https://antigravity.google/docs/boost/) and
[models](https://antigravity.google/docs/models/) docs, checked 19 December 2026.

**A checker on another model** (/swarm, all plans)

```text
/swarm Add retry with exponential backoff to the HTTP client in pkg/httpclient and the webhook sender in pkg/webhooks. Run the verifier on a different model than the workers, and have it check for race conditions and run go test -race ./....
```

**Tests in parallel** (/swarm)

```text
/swarm Add unit tests for the date utilities in src/utils/date.ts and the currency formatter in src/utils/currency.ts, and run npm test to verify.
```

**Read-only investigation** (/swarm)

```text
/swarm Find out why our CLI takes four seconds to start. Have three read-only workers investigate module imports, configuration loading, and plugin discovery separately, then combine their findings on the board into a ranked list of fixes.
```

**One hard bug** (/boost, paid plans)

```text
/boost Investigate the race condition in the session cache and implement a thread-safe fix with tests.
```

**Orchestrator from the command line** (Google AI Pro or Ultra)

```bash
agy -p "Add input validation to the signup form and run the tests." --model "Orchestrator (Carbon)"
```
