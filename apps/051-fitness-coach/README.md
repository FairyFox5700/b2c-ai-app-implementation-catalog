# 51. Fitness coach

A proposed conversational coach that turns goals, equipment, and schedule into daily training guidance. Journey: consent and goal intake, readiness screening, plan, guided session with live adjustments, weekly review. It does not diagnose or replace doctors or qualified trainers.

![Fitness coach architecture](../../docs/diagrams/mermaid/06-health-wellness-pets/051-fitness-coach.svg)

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

**Configured flow:** `Mobile app -> API gateway -> Coach agent -> Planner/Safety rules -> Profile + Activity store -> Wearable connectors`

**Configured tools:** Coach agent, Planner/Safety rules, Profile + Activity store

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/06-health-wellness-pets/source/051-fitness-coach.mmd)
- [Complete architecture explanation](../../docs/architectures/06-health-wellness-pets.md#fitness-coach)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
