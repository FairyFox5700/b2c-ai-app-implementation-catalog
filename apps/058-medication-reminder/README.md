# 58. Medication reminder

A proposed reminder service that helps users and caregivers remember prescribed medicines. Journey: consent, enter or scan regimen, confirm schedule, receive reminders, log doses, share summaries. It does not diagnose, prescribe, or change doses, and does not replace physicians or pharmacists.

![Medication reminder architecture](../../docs/diagrams/mermaid/06-health-wellness-pets/058-medication-reminder.svg)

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

**Configured flow:** `App/SMS -> Reminder API -> Regimen store -> Scheduler -> Notification service -> Adherence log -> Caregiver alerts`

**Configured tools:** Reminder API, Regimen store, Scheduler, Notification service, Adherence log

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/06-health-wellness-pets/source/058-medication-reminder.mmd)
- [Complete architecture explanation](../../docs/architectures/06-health-wellness-pets.md#medication-reminder)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
