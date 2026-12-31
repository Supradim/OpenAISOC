"""Core data models (stdlib dataclasses, intentionally dependency-free)."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Any


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class Alert:
    id: str
    title: str
    source: str
    severity: str  # low | medium | high | critical
    raw: dict[str, Any] = field(default_factory=dict)
    created_at: str = field(default_factory=_now)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class Finding:
    """A single piece of evidence produced by an agent or connector."""
    kind: str
    summary: str
    data: dict[str, Any] = field(default_factory=dict)
    confidence: float = 0.5

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class TriageResult:
    alert_id: str
    verdict: str  # true_positive | false_positive | needs_review
    severity: str
    confidence: float = 0.5
    reasoning: str = ""
    findings: list[Finding] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        return d


@dataclass
class Case:
    """An incident / investigation case aggregating alerts and actions."""
    id: str
    title: str
    severity: str = "medium"
    status: str = "open"  # open | investigating | contained | closed
    alerts: list[Alert] = field(default_factory=list)
    findings: list[Finding] = field(default_factory=list)
    actions: list[dict[str, Any]] = field(default_factory=list)
    timeline: list[dict[str, Any]] = field(default_factory=list)
    created_at: str = field(default_factory=_now)

    def log(self, event: str, **data: Any) -> None:
        self.timeline.append({"ts": _now(), "event": event, **data})

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "severity": self.severity,
            "status": self.status,
            "alerts": [a.to_dict() for a in self.alerts],
            "findings": [f.to_dict() for f in self.findings],
            "actions": self.actions,
            "timeline": self.timeline,
            "created_at": self.created_at,
        }


@dataclass
class ActionRequest:
    """A proposed response action, subject to policy/approval."""
    name: str
    target: str
    params: dict[str, Any] = field(default_factory=dict)
    risk: str = "medium"  # low | medium | high | critical
    requires_approval: bool = True
    approved: bool | None = None
    result: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
