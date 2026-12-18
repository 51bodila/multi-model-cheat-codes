# Sources

Every setting and number in this repo, with the exact words and the page it comes from. All pages were checked on
18 December 2026.

## Anthropic (Claude Code)

[Advisor](https://code.claude.com/docs/en/advisor)
- "pairing a faster main model with a stronger advisor typically costs less than running the stronger model throughout."
- "available to both subscription and API-billed accounts"
- "an advisor must rank at or above your session's main model"
- "It adds less value on short tasks where there is little to plan, or on work where every turn needs the strongest model."
- "Fable 5.2 requires Claude Code v2.1.321 or later"
- "It isn't available on Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry."
- "Run `/advisor` with no argument to print the current advisor model and the aliases it accepts."

[Model configuration: opusplan](https://code.claude.com/docs/en/model-config#opusplan-model-setting)
- "Special mode that uses `opus` during plan mode, then switches to `sonnet` for execution"
- "This pairs Opus's reasoning for planning with Sonnet's efficiency for execution."

[Settings](https://code.claude.com/docs/en/settings)
- `.claude/settings.local.json`: "You, in this one project only. Claude Code keeps it out of git when it creates the
  file; if you create it by hand, add it to `.gitignore` yourself"

[Costs](https://code.claude.com/docs/en/costs)
- "For simple subagent tasks, specify `model: haiku`"

[Changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md)
- 2.1.325: "Fixed subagents with their own model being moved to the plan-mode model when the model setting is
  `opusplan` or `haiku`"
- 2.1.330: "Fixed a subagent's own subagents and forks running on the plan-mode model in plan mode under `opusplan`
  or `haiku`"

[Pricing](https://claude.com/pricing) and
[Use Claude Code with your Pro, Max or Ultra plan](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan)
- Pricing table, Free / Pro / Max / Ultra: "Claude Code | No | Yes | Yes | Yes"
- "With Pro, Max, and Ultra plans, you now have access to both Claude on the web, desktop, and mobile apps and Claude
  Code in your terminal with one unified subscription."

[Claude Fable models on your plan](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)
- "Fable models aren't available on the Free plan."
- "Pro plans and standard seats on Team plans: Fable models aren't included in your plan's usage limits. You can use
  them with usage credits, which let you pay for usage beyond what your plan includes."
- Max and Ultra: "You can use up to 50% of your weekly usage limits on Fable models at no extra cost."

[Building multi-agent systems](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)
- "multi-agent implementations typically use 3-10x more tokens than single-agent approaches for equivalent tasks."

## OpenAI (Codex)

[Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
- "Use Sol for everyday agents that plan, use tools, and check their work."
- "Use Astra for complex investigations that span several services."
- GPT-6 Luna: "Use for fast, narrowly scoped agents handling clear, repeatable, or high-volume work."
- The `pr_explorer` and `reviewer` agent files in SETUP.md are this page's examples, copied as they are.
- Example prompt: "Review this branch against main. Have pr_explorer map the affected code paths, reviewer find real
  risks, and docs_researcher verify the framework APIs that the patch relies on." (SETUP.md uses it without
  docs_researcher, which also needs OpenAI's docs MCP server.)
- "subagent workflows consume more tokens than comparable single-agent runs."

[Codex pricing](https://learn.chatgpt.com/docs/pricing)
- ChatGPT Plus, estimated local messages per 5 hours: GPT-6.3 Astra 18-150, GPT-6.2 Sol 17-180, GPT-6 Luna 350-3,000.
- "These estimates are not fixed message limits."

[Codex source code](https://github.com/openai/codex) (Apache-2.0)
- Project agent files load only in a trusted project: project `.codex/config.toml` layers are "loaded but disabled
  when untrusted" (`codex-rs/config/src/loader/mod.rs`).
- Agent files can't widen permissions: "Roles may customize the child or reduce its capabilities, but never replace
  the parent session's authority." (`codex-rs/core/src/agent/role.rs`)

## Google (Antigravity and Gemini)

[Choosing a model: pair models](https://aistudio.google.com/docs/choosing-a-model#pair-models)
- "A common pattern pairs `gemini-4-neon` or `gemini-4-carbon` with `gemini-helium`."
- "Have Carbon or Neon design system interfaces or isolate a hard bug on the first turn. Then pass
  previous_interaction_id to Helium to write the code edits, run parallel subagent tasks, and iterate on tests at lower
  latency and cost."

[Antigravity models](https://antigravity.google/docs/models/)
- Orchestrator Settings: Planner is Gemini Neon (default), Gemini Carbon or Claude Opus 5.5. Executor is Gemini Helium,
  Gemini Hydrogen (default), Gemini Neon or Claude Sonnet 5.5.
- Orchestrator needs a paid Google AI Pro or Ultra plan.
- Orchestrator works "using fewer tokens than running the planner alone".

[Gemini 4 Hydrogen in Google Antigravity](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity)
- "On Terminal-Bench 4.1, Orchestrator reached near-Carbon task success rates while, on average, consuming 24% less
  quota and completing 19% faster."

[Gemini 4 Carbon in Google Antigravity](https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity) and
[/swarm](https://antigravity.google/docs/swarm/)
- "parallel multi-agent systems consume quota much faster than a standard chat."

## Added 19 December 2026

OpenAI
- [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents): Example 1 (pr_explorer, reviewer,
  docs_researcher and its project config) and Example 2 (code_mapper, browser_debugger, ui_fixer and its project
  config), copied in `codex/`. "If you select GPT-6 Luna explicitly, start with `high`."
- [codex-plugin-cc](https://github.com/openai/codex-plugin-cc): the install steps and requirements in
  `mixing-companies/`.
- [Codex orchestrator prompt](https://github.com/openai/codex/blob/main/codex-rs/core/templates/agents/orchestrator.md)
  (Apache-2.0) and the [Codex prompting guide](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra): rules lines
  2 to 4.
- [Maintaining software with the GPT-6 family](https://developers.openai.com/blog/maintaining-software-with-the-gpt-6-family):
  "GPT-6.1 Sol Ultra produced 92% as many findings as GPT-6 Astra Ultra at 14% of the API cost."
- [API pricing](https://developers.openai.com/api/docs/pricing).

Anthropic
- [code-review plugin](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review)
  (Apache-2.0): the haiku, sonnet and Opus agent lines.
- [The advisor strategy](https://claude.com/blog/the-advisor-strategy): the SWE-bench Multilingual and BrowseComp
  numbers.
- [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system): "outperformed
  single-agent Claude Opus 4 by 90.2% on our internal research eval".
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices):
  rules line 1.
- [Subagents](https://code.claude.com/docs/en/sub-agents), [agent teams](https://code.claude.com/docs/en/agent-teams)
  and [memory](https://code.claude.com/docs/en/memory): the quotes in `claude-code/` and `rules/`.
- [API pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- [Plan big, execute small](https://github.com/anthropics/claude-cookbooks/blob/main/managed_agents/CMA_plan_big_execute_small.ipynb)
  (cookbook).

Google
- [Choosing a model](https://aistudio.google.com/docs/choosing-a-model): the pair-models code in `gemini-api/`, the
  model table and the thinking levels.
- [Models](https://antigravity.google/docs/models/), [subagents](https://antigravity.google/docs/subagents/),
  [/swarm](https://antigravity.google/docs/swarm/), [/boost](https://antigravity.google/docs/boost/) and
  [/teamwork](https://antigravity.google/docs/teamwork/): the quotes and prompts in `antigravity/` and `prompts/`.
- [Antigravity terms](https://antigravity.google/terms/): headless use from another harness.
- [Antigravity rules](https://antigravity.google/docs/rules): Antigravity reads `AGENTS.md` (the optional rules step).
- [agents-cli template AGENTS.md](https://github.com/google/agents-cli/blob/main/extensions/claude/template/AGENTS.md)
  (Apache-2.0): rules lines 5 and 6.
- [Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/):
  +80.9% on tasks that split, 39 to 70% worse on step-by-step tasks.
- [Gemini API pricing](https://aistudio.google.com/docs/pricing).

Other
- [arXiv 2607.21656](https://arxiv.org/abs/2607.21656): the cross-company review study, 116 coding tasks.
