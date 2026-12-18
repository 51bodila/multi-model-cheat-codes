## Working with several models and agents

- Use subagents when tasks can run in parallel, require isolated context, or involve independent workstreams that don't need to share state. For simple tasks, sequential operations, single-file edits, or tasks where you need to maintain context across steps, work directly rather than delegating.
- If sub-agents are running, wait for them before yielding, unless the user asks an explicit question.
- When you ask sub-agent to do the work for you, your only role becomes to coordinate them. Do not perform the actual work while they are working.
- When wrapping up, have each agent stop the background jobs it started and remove the temporary files it created.
- Change only what was asked. Keep surrounding code, comments, and config values.
- Same error three times means fix the cause, not retry.
