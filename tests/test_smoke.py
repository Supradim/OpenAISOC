from openaisoc.connectors.base import MockConnector
from openaisoc.core.agent import Agent
from openaisoc.llm.base import MockLLM


def test_demo_pipeline_runs():
    agent = Agent(llm=MockLLM(), connectors=[MockConnector()])
    alerts = MockConnector().fetch_alerts()
    case, report = agent.run(alerts)
    assert len(case.alerts) == 3
    assert case.findings
    assert case.actions
    assert "# Case" in report


def test_high_risk_actions_need_approval_by_default():
    agent = Agent(llm=MockLLM(), connectors=[MockConnector()])
    case, _ = agent.run(MockConnector().fetch_alerts())
    pending = [a for a in case.actions if a["requires_approval"]]
    assert pending
    assert all(a["approved"] is None for a in pending)
