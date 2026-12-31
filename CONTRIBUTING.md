# Contributing to OpenAISOC

Thanks for helping build an open AI SOC! 🎉

## Ways to contribute
- New **Connectors** (SIEM / EDR / Firewall / TI / ITSM / Chat)
- New **Agents**, prompts, or **Playbooks**
- Test data, mock attack scenarios, evaluation benchmarks
- Docs, translations, deployment templates

## Dev setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
python -m openaisoc.cli demo --provider mock
pytest -q
```

## Ground rules
- Keep the core dependency-free where possible; heavy deps go in optional extras.
- **Safety first**: response actions must go through `Policy` and default to requiring approval.
- No secrets or real customer data in commits / examples / tests.
- Small, focused PRs with a clear description and tests.

## Commit style
`feat(connector): add wazuh connector` / `fix(triage): dedupe findings` / `docs: ...`
