# 107. Consumer complaint assistant

Helps consumers resolve problems with purchases, services, subscriptions or fees. The user describes the issue and uploads receipts; the assistant identifies rights, builds an evidence timeline, drafts a complaint, picks the channel (merchant, chargeback, regulator, ombudsman) and tracks deadlines.

![Consumer complaint assistant architecture](../../docs/diagrams/mermaid/10-creative-social-public/107-consumer-complaint-assistant.svg)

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

**Configured flow:** `Chat UI -> case builder -> evidence extractor -> rights retrieval statutes/regulator guidance -> letter drafter -> channel router/tracker`

**Configured tools:** case builder, evidence extractor, rights retrieval statutes/regulator guidance, letter drafter

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/10-creative-social-public/source/107-consumer-complaint-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/10-creative-social-public.md#consumer-complaint-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
