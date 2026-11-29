# 43. Savings-goal coach

A proposed coach that helps users define, size and keep savings goals such as an emergency fund, deposit or holiday. The user states a target and deadline, receives a feasible contribution schedule, sees progress, and gets encouragement and re-planning when life changes.

![Savings-goal coach architecture](../../docs/diagrams/mermaid/05-finance-legal-automotive/043-savings-goal-coach.svg)

## Run locally

From this directory:

```bash
dotnet run --project ../../src/B2CAppHost/B2CAppHost.csproj -- --profile app.json
```

Open the printed local URL. The web application exposes:

- an interactive request form;
- an approval checkbox for consequential actions;
- the application-specific architecture diagram;
- the eight-stage execution trace;
- `GET /api/profile` and `POST /api/run` JSON endpoints.

## How it works

1. Authenticate and validate the request.
2. Load minimal trusted context and workflow state.
3. Build a structured proposal using only the tools in `app.json`.
4. Ground decisions using current data and typed tools.
5. Apply deterministic policy and schema validation.
6. Pause state-changing actions for explicit approval.
7. Execute with idempotency, timeout and bounded retries.
8. Persist the outcome and emit redacted audit/evaluation events.

**Configured flow:** `Goal intake -> feasibility engine -> schedule planner -> progress tracker -> nudge agent -> notifications`

**Configured tools:** feasibility engine, schedule planner, progress tracker, nudge agent

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/05-finance-legal-automotive/source/043-savings-goal-coach.mmd)
- [Complete architecture explanation](../../docs/architectures/05-finance-legal-automotive.md#savings-goal-coach)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
