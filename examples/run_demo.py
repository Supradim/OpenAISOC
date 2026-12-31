"""Run the offline demo: python examples/run_demo.py"""
from openaisoc.connectors.base import MockConnector
from openaisoc.core.agent import Agent
from openaisoc.llm.base import MockLLM

agent = Agent(llm=MockLLM(), connectors=[MockConnector()])
case, report = agent.run(MockConnector().fetch_alerts())
print(report)
