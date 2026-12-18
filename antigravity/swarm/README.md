# /swarm

Works on every plan, as a preview. Source: https://antigravity.google/docs/swarm

Google's example:

```
/swarm Add unit tests for the date utilities in src/utils/date.ts and the currency formatter in src/utils/currency.ts, and run npm test to verify.
```

Google's example with a checker on another model:

```
/swarm Add retry with exponential backoff to the HTTP client in pkg/httpclient and the webhook sender in pkg/webhooks. Run the verifier on a different model than the workers, and have it check for race conditions and run go test -race ./....
```

Google's warning: "parallel multi-agent systems consume quota much faster than a standard chat."
Source: https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity
