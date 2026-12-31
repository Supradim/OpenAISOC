"""LLM provider abstraction: model-agnostic by design."""
from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class LLMProvider(ABC):
    name: str = "base"

    @abstractmethod
    def complete(self, system: str, user: str, **kwargs: Any) -> str:
        """Return the model's text completion."""


class MockLLM(LLMProvider):
    """Deterministic offline provider used for tests and demos."""
    name = "mock"

    def complete(self, system: str, user: str, **kwargs: Any) -> str:
        return (
            "MOCK_LLM: based on the provided evidence, this alert likely involves "
            "credential brute-force and/or post-exploitation activity. "
            "Recommended: escalate, enrich indicators, isolate affected host after approval."
        )
