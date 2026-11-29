# 96. Music-discovery assistant

Helps listeners find new music that matches mood, activity, taste and curiosity, and explains why. The user connects a streaming account or describes preferences, asks for things like "post-rock for focus, nothing with vocals", receives a short explained playlist, gives feedback, and saves results back to their service.

![Music-discovery assistant architecture](../../docs/diagrams/mermaid/10-creative-social-public/096-music-discovery-assistant.svg)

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

**Configured flow:** `Chat/voice UI -> taste-profile service -> candidate retrieval -> ranking and explainer agent -> playlist writer`

**Configured tools:** taste-profile service, candidate retrieval, ranking and explainer agent

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/10-creative-social-public/source/096-music-discovery-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/10-creative-social-public.md#music-discovery-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
