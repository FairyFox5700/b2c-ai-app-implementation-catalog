# 66. Language-learning tutor

Gives learners conversational practice, corrections and spaced review in a target language. A learner sets a goal and level, chats or speaks through a scenario, receives gentle feedback, then reviews personalized flashcards and weekly progress summaries.

![Language-learning tutor architecture](../../docs/diagrams/mermaid/07-education-learning/066-language-learning-tutor.svg)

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

**Configured flow:** `Learner app text/voice -> Session API -> Tutor agent -> LLM + CEFR curriculum -> Feedback + SRS scheduler -> Progress DB`

**Configured tools:** Session API, Tutor agent, LLM + CEFR curriculum, Feedback + SRS scheduler

## Files and deeper documentation

- [Editable Mermaid source](../../docs/diagrams/mermaid/07-education-learning/source/066-language-learning-tutor.mmd)
- [Complete architecture explanation](../../docs/architectures/07-education-learning.md#language-learning-tutor)
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
