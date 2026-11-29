# 47. Tax-document organizer

A proposed assistant that collects, classifies and checks tax paperwork for a tax year. The user uploads receipts, payslips, bank and broker statements, receives an organized folder with a checklist of expected documents, missing-item alerts, and an export package for themselves or their accountant.

![Tax-document organizer architecture](../../docs/diagrams/mermaid/05-finance-legal-automotive/047-tax-document-organizer.svg)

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

**Configured flow:** `Upload/email inbox -> OCR -> document classifier -> field extractor -> checklist engine -> reviewed export pack`

**Configured tools:** OCR, document classifier, field extractor, checklist engine

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/05-finance-legal-automotive/source/047-tax-document-organizer.mmd)
- [Complete architecture explanation](../../docs/architectures/05-finance-legal-automotive.md#tax-document-organizer)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
