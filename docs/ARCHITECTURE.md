# Architecture

OpenAISOC is organized around four layers:

1. **Connectors** — normalize alerts/entities from external security tools.
2. **Core** — models (`Alert`, `Finding`, `Case`, `ActionRequest`), `Policy` engine, and `Agent` orchestrator.
3. **Agents** — Triage → Investigation → Response → Report. Each agent can call tools via the runtime.
4. **Interfaces** — CLI, REST API, and (planned) Web Console.

## Data flow
```
Connector.fetch_alerts() -> [Alert]
        -> Agent.triage(alert) -> TriageResult
        -> Agent.investigate(case) -> [Finding]
        -> Agent.propose_response(case) -> [ActionRequest] -> Policy.evaluate()
        -> Agent.report(case) -> Markdown
```

## Safety model
- Response actions never execute directly; they pass through `Policy`.
- `Policy(auto_approve_max=None)` (default) requires human approval for everything.
- An allowlist of actions can be enforced per deployment.
- Every stage appends to `Case.timeline` for auditability.

## Extending
Implement `Connector` in `openaisoc/connectors/` and register it; implement `LLMProvider` in `openaisoc/llm/`.
