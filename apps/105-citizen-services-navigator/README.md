# 105. Citizen-services navigator

Helps residents find and complete government services such as renewing a passport, registering a business, claiming benefits or paying a fine. A user describes the need in plain language, the assistant identifies the correct service, jurisdiction, eligibility, documents, fees and deadlines, walks them through steps, and hands off to the official portal or a human office.

![Citizen-services navigator architecture](../../docs/diagrams/mermaid/10-creative-social-public/105-citizen-services-navigator.svg)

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

**Configured flow:** `Chat/voice -> intent and jurisdiction router -> service-knowledge retrieval -> guidance agent -> checklist/appointment tools -> human handoff`

**Configured tools:** intent and jurisdiction router, service-knowledge retrieval, guidance agent, checklist/appointment tools

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/10-creative-social-public/source/105-citizen-services-navigator.mmd)
- [Complete architecture explanation](../../docs/architectures/10-creative-social-public.md#citizen-services-navigator)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
