# What the companies measured

Their own tests, on the models they name. Your tasks will differ.

| Setup | Result | Source |
| --- | --- | --- |
| Claude Sonnet with an Opus advisor, SWE-bench Multilingual | +2.7 points against Sonnet alone, 11.9% lower cost per task | [Anthropic](https://claude.com/blog/the-advisor-strategy) |
| Claude Haiku with an Opus advisor, BrowseComp | 41.2% against 19.7% alone; 85% cheaper per task than Sonnet alone, with a 29% lower score | [Anthropic](https://claude.com/blog/the-advisor-strategy) |
| Claude Opus 4 lead with Sonnet 4 subagents, research tasks (older models) | "outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval", and "multi-agent systems use about 15× more tokens than chats" | [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) |
| GPT-6.1 Sol Ultra against GPT-6 Astra Ultra, one code audit | "92% as many findings" "at 14% of the API cost" | [OpenAI](https://developers.openai.com/blog/maintaining-software-with-the-gpt-6-family) |
| Antigravity Orchestrator with Carbon and Hydrogen, Terminal-Bench 4.1 | "near-Carbon task success rates", "24% less quota", "19% faster" | [Google](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity) |
| Several agents on tasks that split, 180 setups | +80.9% with a coordinator on Finance-Agent | [Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) |
| Several agents on step-by-step tasks | 39 to 70% worse on PlanCraft, in every multi-agent variant | same page |

## API prices

US dollars per 1M tokens, input / output, standard rate. Subscriptions count usage differently.

| Company | Biggest | | | Smallest |
| --- | --- | --- | --- | --- |
| Anthropic ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)) | Fable 5.2: $8 / $40 | Opus 5.5: $4 / $20 | Sonnet 5.5: $2 / $10 | Haiku 5.5: $0.10 / $0.50 (prompts up to 100,000 tokens) |
| OpenAI ([pricing](https://developers.openai.com/api/docs/pricing)) | GPT-6.3 Astra: $8 / $40 | GPT-6.2 Sol: $2 / $10 | GPT-6.1 Terra: $1 / $5 | GPT-6 Luna: $0.10 / $0.50 |
| Google ([pricing](https://aistudio.google.com/docs/pricing)) | Gemini 4 Carbon: $4 / $20 | Gemini 4 Neon: $3 / $15 | Gemini Helium: $1.50 / $7.50 | Gemini 3.5 Flash-Lite: $0.30 / $2.50 |
