# 94. Photography coach

Helps hobbyist photographers improve through photo critique, shoot planning and practice drills. The user states a goal such as portraits or night skies, uploads images with optional EXIF, receives a structured critique of composition, exposure, focus and editing, gets one short assignment for the next outing, and later sees progress against earlier shots.

![Photography coach architecture](../../docs/diagrams/mermaid/10-creative-social-public/094-photography-coach.svg)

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

**Configured flow:** `Web/mobile app -> upload service -> EXIF + vision analysis -> critique agent -> lesson planner -> progress store`

**Configured tools:** upload service, EXIF + vision analysis, critique agent, lesson planner

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/10-creative-social-public/source/094-photography-coach.mmd)
- [Complete architecture explanation](../../docs/architectures/10-creative-social-public.md#photography-coach)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
