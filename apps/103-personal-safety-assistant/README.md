# 103. Personal safety assistant

Helps individuals reduce risk in daily life and respond when they feel unsafe, such as when walking home late or meeting someone new. Users set trusted contacts and check-in rules, start a monitored journey, receive route and situational guidance, and can trigger an escalation that alerts contacts and points to emergency services.

![Personal safety assistant architecture](../../docs/diagrams/mermaid/10-creative-social-public/103-personal-safety-assistant.svg)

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

**Configured flow:** `Mobile app -> safety-session service -> risk and route tools -> check-in monitor -> escalation engine -> contacts and emergency handoff`

**Configured tools:** safety-session service, risk and route tools, check-in monitor, escalation engine

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/10-creative-social-public/source/103-personal-safety-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/10-creative-social-public.md#personal-safety-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
