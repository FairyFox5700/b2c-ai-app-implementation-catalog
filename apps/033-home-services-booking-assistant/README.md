# 33. Home-services booking assistant

Finds, vets, and books home-service providers such as plumbers, cleaners, and electricians. The user describes the job, receives quotes and availability from vetted providers, compares them, books a slot, and follows up after the visit.

![Home-services booking assistant architecture](../../docs/diagrams/mermaid/04-home-property/033-home-services-booking-assistant.svg)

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

**Configured flow:** `Chat/photos -> Job intake agent -> Provider search -> Quote/availability connectors -> Comparison -> Approval -> Booking/follow-up`

**Configured tools:** Job intake agent, Provider search, Quote/availability connectors, Comparison, Approval

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/04-home-property/source/033-home-services-booking-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/04-home-property.md#home-services-booking-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
