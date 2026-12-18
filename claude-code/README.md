# Claude Code

Three ready settings files, one per folder. Each one is the whole file: it goes to `.claude/settings.local.json` in
your project (or you merge its keys into the one you have). Your agent does this for you when you paste the line from
the [main README](../README.md).

| Folder | Brain | Does the work | Plan |
| --- | --- | --- | --- |
| [advisor-opus](advisor-opus/settings.local.json) | Opus 5.5 as the advisor | Sonnet 5.5 | Pro, Max, Ultra, Team, Enterprise |
| [advisor-fable](advisor-fable/settings.local.json) | Fable 5.2 as the advisor | Sonnet 5.5 | Max or Ultra (on Pro it bills to usage credits) |
| [opusplan](opusplan/settings.local.json) | Opus 5.5 in plan mode | Sonnet 5.5 | Pro, Max, Ultra, Team, Enterprise |

## Advisor

From [Anthropic's advisor docs](https://code.claude.com/docs/en/advisor):

- "pairing a faster main model with a stronger advisor typically costs less than running the stronger model
  throughout."
- "an advisor must rank at or above your session's main model"
- "It adds less value on short tasks where there is little to plan, or on work where every turn needs the strongest
  model."
- In a session: `/model sonnet`, then `/advisor opus` (or `/advisor fable`). "Run `/advisor` with no argument to print
  the current advisor model and the aliases it accepts."
- "It isn't available on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry." It also needs a feature
  flag from Anthropic, so it's off when `DISABLE_TELEMETRY` is set. Use opusplan there.

## opusplan

From [Anthropic's model docs](https://code.claude.com/docs/en/model-config#opusplan-model-setting):

- "Special mode that uses `opus` during plan mode, then switches to `sonnet` for execution"
- "This pairs Opus's reasoning for planning with Sonnet's efficiency for execution."
- Opus works only in plan mode. Press Shift+Tab to enter it.

## Cheaper subagents

- [Costs docs](https://code.claude.com/docs/en/costs): "For simple subagent tasks, specify `model: haiku`"
- [Subagents docs](https://code.claude.com/docs/en/sub-agents): the `model` field takes "`sonnet`, `opus`, `haiku`,
  `fable`, a full model ID such as `claude-opus-5-5`, or `inherit`." A project subagent named `Explore` "keeps its own
  `model` field, so define one with `model: haiku` to run exploration on a lower-cost model."

## Agent teams (experimental)

- [Agent teams docs](https://code.claude.com/docs/en/agent-teams): "Agent teams are experimental and disabled by
  default."
- [Costs docs](https://code.claude.com/docs/en/costs#agent-team-token-costs): "Use Sonnet for teammates. It balances
  capability and cost for coordination tasks." And: "Agent teams use approximately 7x more tokens than standard
  sessions when teammates run in plan mode".

## Anthropic's own multi-model team

Anthropic's official code-review plugin runs Haiku, Sonnet and Opus agents in one review:
[official-code-review-plugin.md](official-code-review-plugin.md).

## On the API

Anthropic's cookbook has the same idea for Claude Managed Agents, "plan big, execute small":
[notebook](https://github.com/anthropics/claude-cookbooks/blob/main/managed_agents/CMA_plan_big_execute_small.ipynb).

## What you need

- Claude Code 2.1.330 or later (`claude --version`). Fable 5.2 needs 2.1.321, and fixes for subagent models under
  opusplan landed in 2.1.325 and 2.1.330 ([changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)).
- A plan with Claude Code: Pro, Max, Ultra, Team, Enterprise, or an API account. The Free plan doesn't include it
  ([pricing](https://claude.com/pricing)).

## Checked live

18 December 2026, Claude Code 2.1.332: opusplan from project settings, and Sonnet with the Opus advisor from
`.claude/settings.local.json` (`/advisor` printed "Advisor: Opus 5.5"). Both worked, and so did a `model: haiku`
subagent.

## Undo

Delete `.claude/settings.local.json`, or remove only the keys you added. Then start a new session.
