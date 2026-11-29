# 45. Insurance-claim assistant

A proposed assistant that guides a policyholder through preparing and tracking a claim. The user describes the incident, receives a checklist of evidence and deadlines, uploads photos and receipts, gets a drafted claim narrative to review, and tracks insurer correspondence through to settlement or dispute.

![Insurance-claim assistant architecture](../../docs/diagrams/mermaid/05-finance-legal-automotive/045-insurance-claim-assistant.svg)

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

**Configured flow:** `Incident intake -> claim workflow engine -> evidence manager -> drafting agent -> user approval -> insurer submission/tracker`

**Configured tools:** claim workflow engine, evidence manager, drafting agent, user approval

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/05-finance-legal-automotive/source/045-insurance-claim-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/05-finance-legal-automotive.md#insurance-claim-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
