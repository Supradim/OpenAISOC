"""Connector interface: plug OpenAISOC into any security tool."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from ..core.models import Alert


class Connector(ABC):
    """Base class for all connectors (SIEM, EDR, Firewall, TI, ITSM...)."""

    name: str = "base"

    @abstractmethod
    def fetch_alerts(self, limit: int = 50) -> list[Alert]:
        """Return recent alerts normalized to the Alert model."""

    def enrich(self, entity: str) -> dict[str, Any]:
        """Look up an entity (IP, hash, user, host). Optional."""
        return {}

    def execute(self, action_name: str, target: str, params: dict[str, Any]) -> str:
        """Execute a response action. Read-only connectors should refuse."""
        raise NotImplementedError(f"{self.name} does not support actions")


class MockConnector(Connector):
    """Built-in mock connector so the demo runs with zero dependencies."""

    name = "mock"

    def __init__(self) -> None:
        self._alerts = [
            Alert(
                id="ALRT-1001",
                title="Multiple failed logins from 203.0.113.77",
                source="mock-siem",
                severity="high",
                raw={"src_ip": "203.0.113.77", "user": "alice", "attempts": 482, "country": "XX"},
            ),
            Alert(
                id="ALRT-1002",
                title="PowerShell encoded command on FIN-LAPTOP-03",
                source="mock-edr",
                severity="critical",
                raw={"host": "FIN-LAPTOP-03", "user": "bob", "process": "powershell.exe", "cmd": "-enc SQBFAFgA"},
            ),
            Alert(
                id="ALRT-1003",
                title="Outbound connection to known C2 198.51.100.9",
                source="mock-ndr",
                severity="high",
                raw={"src_host": "FIN-LAPTOP-03", "dst_ip": "198.51.100.9", "dst_port": 443},
            ),
        ]

    def fetch_alerts(self, limit: int = 50) -> list[Alert]:
        return self._alerts[:limit]

    def enrich(self, entity: str) -> dict[str, Any]:
        intel = {
            "203.0.113.77": {"reputation": "malicious", "tags": ["bruteforce", "scanner"]},
            "198.51.100.9": {"reputation": "malicious", "tags": ["c2", "cobalt-strike"]},
            "FIN-LAPTOP-03": {"role": "finance-laptop", "owner": "bob", "criticality": "high"},
            "bob": {"role": "finance", "mfa": False},
        }
        return intel.get(entity, {"reputation": "unknown", "tags": []})

    def execute(self, action_name: str, target: str, params: dict[str, Any]) -> str:
        return f"mock:{action_name}({target})"
