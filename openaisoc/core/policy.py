"""Policy engine: gates all response actions (default read-only)."""
from __future__ import annotations

from dataclasses import dataclass

from .models import ActionRequest

RISK_ORDER = {"low": 0, "medium": 1, "high": 2, "critical": 3}


@dataclass
class Policy:
    """Simple policy: auto-approve actions at or below `auto_approve_max` risk."""
    auto_approve_max: str | None = None  # None => everything needs approval
    allowed_actions: set[str] | None = None  # None => allow all

    def evaluate(self, action: ActionRequest) -> ActionRequest:
        if self.allowed_actions is not None and action.name not in self.allowed_actions:
            action.requires_approval = True
            action.approved = False
            action.result = "blocked: action not in allowlist"
            return action
        if self.auto_approve_max is not None and RISK_ORDER.get(action.risk, 3) <= RISK_ORDER[self.auto_approve_max]:
            action.requires_approval = False
            action.approved = True
            action.result = "auto-approved"
        return action
