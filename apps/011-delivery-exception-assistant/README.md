# 11. Delivery-exception assistant

Detects and resolves delivery problems such as delays, failed attempts, damage, lost parcels and address issues. The customer is notified before they ask, picks a resolution (reschedule, pickup point, reship, refund), and the case is closed or escalated.

![Delivery-exception assistant architecture](../../docs/diagrams/mermaid/01-commerce-retail/011-delivery-exception-assistant.svg)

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

**Configured flow:** `Carrier events -> exception detector -> case manager -> resolution agent -> carrier actions | reship/refund engine | customer messaging -> outcome tracking`

**Configured tools:** exception detector, case manager, resolution agent, carrier actions, reship/refund engine, customer messaging

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/01-commerce-retail/source/011-delivery-exception-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/01-commerce-retail.md#delivery-exception-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
