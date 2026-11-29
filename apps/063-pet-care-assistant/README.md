# 63. Pet-care assistant

A proposed assistant helping owners manage routines for feeding, exercise, grooming, vaccines, and general care. Journey: consent, pet profile, schedule setup, daily reminders, Q&A, record storage. It does not diagnose animals or replace veterinarians.

![Pet-care assistant architecture](../../docs/diagrams/mermaid/06-health-wellness-pets/063-pet-care-assistant.svg)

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

**Configured flow:** `App -> Pet-care agent -> Pet profile + Care calendar -> Knowledge base -> Urgency rules -> Vet handoff`

**Configured tools:** Pet-care agent, Pet profile + Care calendar, Knowledge base, Urgency rules

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/06-health-wellness-pets/source/063-pet-care-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/06-health-wellness-pets.md#pet-care-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
