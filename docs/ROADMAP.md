# Roadmap

## v0.0.1 — Skeleton (now)
- [x] Repo scaffold, README, MIT license, contributing/security docs
- [x] Core models, Policy engine, Agent orchestrator (triage → investigation → response → report)
- [x] Mock Connector + Mock LLM, CLI `demo` / `doctor`
- [x] Smoke tests

## v0.1.0 — Real LLM + Triage
- [ ] OpenAI / Anthropic / Ollama providers with retries + structured output
- [ ] Alert dedup & correlation, severity normalization
- [ ] Prompt/response logging + token accounting

## v0.2.0 — Investigation
- [ ] Asset, identity, network, threat-intel connectors
- [ ] Tool runtime with allowlist + timeouts
- [ ] Evidence graph on Case

## v0.3.0 — Response + Playbooks
- [ ] YAML playbook engine
- [ ] Response actions: isolate host, block IP, disable user
- [ ] Approval queue (CLI + chat)

## v0.4.0 — Case Management + Console
- [ ] REST API + WebSocket
- [ ] Web console: alert queue, case timeline, approvals, audit log
- [ ] SQLite/Postgres persistence

## v0.5.0 — Production Connectors
- [ ] Wazuh, Elastic/OpenSearch, Splunk, MISP, VirusTotal, Jira, Feishu, Slack

## v1.0.0 — Production Ready
- [ ] RBAC, multi-tenant, metrics dashboard
- [ ] RAG knowledge base (runbooks, past cases, ATT&CK)
- [ ] Prompt-injection guardrails + evaluation suite
