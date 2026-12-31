"""Agent base + orchestrator: Triage -> Investigation -> Response -> Report."""
from __future__ import annotations

from typing import Any

from .models import ActionRequest, Alert, Case, Finding, TriageResult
from .policy import Policy
from ..connectors.base import Connector
from ..llm.base import LLMProvider


class Agent:
    def __init__(self, llm: LLMProvider, connectors: list[Connector] | None = None, policy: Policy | None = None):
        self.llm = llm
        self.connectors = connectors or []
        self.policy = policy or Policy()

    # --- individual stages (subclasses/extensions can override) ---
    def triage(self, alert: Alert) -> TriageResult:
        facts = {c.name: c.enrich(str(v)) for c in self.connectors for v in _indicators(alert)}
        prompt = f"Alert: {alert.title}\nRaw: {alert.raw}\nIntel: {facts}"
        reasoning = self.llm.complete(
            system="You are a Tier-1 SOC triage analyst. Classify the alert and justify briefly.",
            user=prompt,
        )
        verdict = "true_positive" if alert.severity in ("high", "critical") else "needs_review"
        findings = [Finding(kind="enrichment", summary=f"{k}: {v}", data=v) for k, v in facts.items()]
        return TriageResult(
            alert_id=alert.id,
            verdict=verdict,
            severity=alert.severity,
            confidence=0.7 if findings else 0.5,
            reasoning=reasoning,
            findings=findings,
        )

    def investigate(self, case: Case) -> list[Finding]:
        findings: list[Finding] = []
        for alert in case.alerts:
            for value in _indicators(alert):
                for c in self.connectors:
                    data = c.enrich(str(value))
                    if data:
                        findings.append(Finding(kind="enrichment", summary=f"{value} -> {data}", data=data, confidence=0.8))
        return findings

    def propose_response(self, case: Case) -> list[ActionRequest]:
        actions: list[ActionRequest] = []
        for alert in case.alerts:
            host = alert.raw.get("host") or alert.raw.get("src_host")
            if host and alert.severity in ("high", "critical"):
                actions.append(ActionRequest(name="isolate_host", target=host, risk="high"))
            ip = alert.raw.get("src_ip")
            if ip and alert.severity in ("high", "critical"):
                actions.append(ActionRequest(name="block_ip", target=ip, risk="medium"))
        for a in actions:
            self.policy.evaluate(a)
        return actions

    def report(self, case: Case) -> str:
        lines = [
            f"# Case {case.id}: {case.title}",
            f"- Severity: {case.severity}",
            f"- Status: {case.status}",
            f"- Alerts: {', '.join(a.id for a in case.alerts)}",
            f"- Findings: {len(case.findings)}",
            f"- Actions: {len(case.actions)}",
        ]
        return "\n".join(lines)

    def run(self, alerts: list[Alert]) -> tuple[Case, str]:
        case = Case(id="CASE-0001", title=alerts[0].title if alerts else "Empty case", severity="medium")
        case.alerts = list(alerts)
        case.log("case_created")
        for alert in alerts:
            r = self.triage(alert)
            case.log("triaged", alert_id=alert.id, verdict=r.verdict, confidence=r.confidence)
            case.findings.extend(r.findings)
        case.findings.extend(self.investigate(case))
        for action in self.propose_response(case):
            case.actions.append(action.to_dict())
            if action.approved is False:
                case.log("action_blocked", action=action.name, target=action.target)
            elif action.requires_approval:
                case.log("action_pending_approval", action=action.name, target=action.target)
            else:
                case.log("action_auto_approved", action=action.name, target=action.target)
        case.status = "investigating"
        report = self.report(case)
        case.log("report_generated")
        return case, report


def _indicators(alert: Alert) -> list[Any]:
    keys = ("src_ip", "dst_ip", "host", "src_host", "user", "hash", "domain")
    return [alert.raw[k] for k in keys if alert.raw.get(k)]
