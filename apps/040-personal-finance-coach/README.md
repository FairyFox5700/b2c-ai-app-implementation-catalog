# 40. Personal finance coach

A proposed assistant that gives a household one coherent view of its finances and a prioritized plan. The user connects or enters balances, income, debts and goals, receives a ranked action list (emergency fund, high-interest debt, employer retirement match), then returns for monthly check-ins that track progress and adjust the plan.

![Personal finance coach architecture](../../docs/diagrams/mermaid/05-finance-legal-automotive/040-personal-finance-coach.svg)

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

**Configured flow:** `Web/mobile chat -> API gateway -> orchestrator agent -> finance calc engine | data aggregator | knowledge base -> encrypted store -> audit log`

**Configured tools:** orchestrator agent, finance calc engine, data aggregator, knowledge base, encrypted store

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/05-finance-legal-automotive/source/040-personal-finance-coach.mmd)
- [Complete architecture explanation](../../docs/architectures/05-finance-legal-automotive.md#personal-finance-coach)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
