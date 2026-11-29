# 97. Book-recommendation assistant

Helps readers choose their next book and manage a reading list. The user imports ratings, describes what they want ("hopeful sci-fi, short chapters, no cliffhangers"), receives a handful of explained picks with content notes and availability, and the assistant tracks what they read and reacts to.

![Book-recommendation assistant architecture](../../docs/diagrams/mermaid/10-creative-social-public/097-book-recommendation-assistant.svg)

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

**Configured flow:** `Chat UI -> reader-profile store -> hybrid retrieval metadata + reviews -> recommender agent -> availability checker -> reading list`

**Configured tools:** reader-profile store, hybrid retrieval metadata + reviews, recommender agent, availability checker

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/10-creative-social-public/source/097-book-recommendation-assistant.mmd)
- [Complete architecture explanation](../../docs/architectures/10-creative-social-public.md#book-recommendation-assistant)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
