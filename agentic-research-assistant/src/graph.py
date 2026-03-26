from __future__ import annotations

from src.agent import ResearchAgent
from src.state import AgentState


def run_workflow(query: str) -> AgentState:
    state = AgentState(user_query=query)
    agent = ResearchAgent()
    return agent.run(state)
