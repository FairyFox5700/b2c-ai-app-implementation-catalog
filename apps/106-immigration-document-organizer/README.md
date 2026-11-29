# 106. Immigration-document organizer

Helps applicants organise paperwork for visa, residence or citizenship processes, not provide legal advice or submit filings on their behalf. The user picks a route and uploads documents; the assistant classifies them, extracts dates, tracks expiry, builds an official-requirements checklist and prepares a reviewable package.

![Immigration-document organizer architecture](../../docs/diagrams/mermaid/10-creative-social-public/106-immigration-document-organizer.svg)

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

**Configured flow:** `Secure upload vault -> OCR/classification -> field extraction -> requirements checklist engine -> consistency checker -> export for applicant/lawyer`

**Configured tools:** OCR/classification, field extraction, requirements checklist engine, consistency checker

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/10-creative-social-public/source/106-immigration-document-organizer.mmd)
- [Complete architecture explanation](../../docs/architectures/10-creative-social-public.md#immigration-document-organizer)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
