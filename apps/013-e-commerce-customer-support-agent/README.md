# 13. E-commerce customer-support agent

A general support agent that resolves common customer requests across orders, products, policies and accounts, and hands complex cases to humans. The customer asks in chat or email, gets an answer or action, and can escalate with context preserved.

![E-commerce customer-support agent architecture](../../docs/diagrams/mermaid/01-commerce-retail/013-e-commerce-customer-support-agent.svg)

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

**Configured flow:** `Channel -> router/intent classifier -> support agent -> knowledge RAG | order tools | account tools | specialist sub-agents -> response or human handoff -> QA loop`

**Configured tools:** router/intent classifier, support agent, knowledge RAG, order tools, account tools, specialist sub-agents

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/01-commerce-retail/source/013-e-commerce-customer-support-agent.mmd)
- [Complete architecture explanation](../../docs/architectures/01-commerce-retail.md#e-commerce-customer-support-agent)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
