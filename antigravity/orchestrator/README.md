# Orchestrator: Neon plans, Helium executes

Needs a paid Google AI Pro or Ultra plan. Source: https://antigravity.google/docs/models/

**In the app**

1. Open Settings > Models > Orchestrator Settings.
2. Set the planner to Gemini Neon and the executor to Gemini Helium.
3. Pick Orchestrator in the model selector.

**In the agy CLI**

1. Type `/model` and go to the Orchestrator row.
2. Left and Right choose the planner.
3. Tab chooses the executor (agy 1.5.14 or later).

The default executor is Gemini Hydrogen, so Helium has to be chosen by hand.

| Role | You can choose |
| --- | --- |
| Planner | Gemini Neon, Gemini Carbon, Claude Opus 5.5 |
| Executor | Gemini Helium, Gemini Hydrogen, Gemini Neon, Claude Sonnet 5.5 |
