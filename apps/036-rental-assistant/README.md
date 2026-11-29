# 36. Rental assistant

Helps renters find apartments and manage the rental process. The user sets budget and needs, sees vetted listings with true monthly cost, receives scam warnings, schedules tours, and gets help with applications and lease questions.

![Rental assistant architecture](../../docs/diagrams/mermaid/04-home-property/036-rental-assistant.svg)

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

**Configured flow:** `Chat UI -> Rental listing search -> Scam/cost analyzer -> Tour scheduler -> Application assistant -> Lease explainer`

**Configured tools:** Rental listing search, Scam/cost analyzer, Tour scheduler, Application assistant

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/04-home-property/source/036-rental-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/04-home-property.md#rental-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
