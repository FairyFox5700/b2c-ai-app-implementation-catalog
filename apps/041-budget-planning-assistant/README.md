# 41. Budget-planning assistant

A proposed tool that helps a user build a realistic monthly or annual budget from income, fixed obligations and priorities. Journey: describe income and commitments (or import history), receive a draft budget using a chosen method (zero-based, 50/30/20, envelope), adjust categories conversationally, then get alerts when plans drift.

![Budget-planning assistant architecture](../../docs/diagrams/mermaid/05-finance-legal-automotive/041-budget-planning-assistant.svg)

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

**Configured flow:** `Chat UI -> budget agent -> category model | budget engine | forecast module -> ledger store -> alerts service`

**Configured tools:** budget agent, category model, budget engine, forecast module, ledger store

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/05-finance-legal-automotive/source/041-budget-planning-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/05-finance-legal-automotive.md#budget-planning-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
