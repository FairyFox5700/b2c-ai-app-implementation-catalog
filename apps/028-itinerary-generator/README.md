# 28. Itinerary generator

Produces day-by-day itineraries balancing interests, pace, logistics, and opening hours. The user gives destination, dates, and interests, receives a map-aware schedule, and edits by chat or drag and drop.

![Itinerary generator architecture](../../docs/diagrams/mermaid/03-travel-events/028-itinerary-generator.svg)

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

**Configured flow:** `Preferences -> Candidate POI retrieval -> Route/time optimizer -> Itinerary composer -> Editable map/calendar view -> Export`

**Configured tools:** Candidate POI retrieval, Route/time optimizer, Itinerary composer, Editable map/calendar view

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/03-travel-events/source/028-itinerary-generator.mmd)
- [Complete architecture explanation](../../docs/architectures/03-travel-events.md#itinerary-generator)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
