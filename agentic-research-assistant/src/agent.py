from __future__ import annotations

from typing import List

from src.state import AgentState
from src.tools.notes_store import add_notes
from src.tools.source_summarizer import summarize_results
from src.tools.web_search import search_web
from src.utils.logger import log_event


SEARCH_HINTS = {
    "compare",
    "recent",
    "current",
    "identify",
    "summarize",
    "research",
    "risks",
    "approaches",
    "sources",
    "evidence",
}

DIRECT_HINTS = {
    "difference",
    "define",
    "what is",
    "workflow",
    "agent",
}


class ResearchAgent:
    def route_question(self, state: AgentState) -> None:
        query_lower = state.user_query.lower()
        keyword_match = any(hint in query_lower for hint in SEARCH_HINTS)
        long_query = len(state.user_query.split()) > 10
        direct_only = query_lower.startswith("what is") and len(state.user_query.split()) < 10

        if keyword_match or long_query:
            state.needs_search = True
            state.route_reason = "Query appears research-heavy or likely benefits from external information."
        elif direct_only or any(h in query_lower for h in DIRECT_HINTS):
            state.needs_search = False
            state.route_reason = "Query can likely be handled directly with a conceptual explanation."
        else:
            state.needs_search = False
            state.route_reason = "Defaulted to direct response because search was not clearly required."

        state.plan = [
            "Route the question",
            "Search for information" if state.needs_search else "Answer directly",
            "Store notes" if state.needs_search else "Draft conceptual answer",
            "Generate final response",
        ]
        log_event(
            state,
            "route_question",
            {
                "needs_search": state.needs_search,
                "reason": state.route_reason,
            },
        )

    def search_sources(self, state: AgentState) -> None:
        if not state.needs_search:
            return
        results = search_web(state.user_query)
        state.search_results = results
        log_event(
            state,
            "search_sources",
            {
                "query": state.user_query,
                "results_count": len(results),
            },
        )

    def summarize_sources(self, state: AgentState) -> None:
        if not state.search_results:
            return
        notes = summarize_results(state.search_results)
        add_notes(state, notes)
        log_event(
            state,
            "summarize_sources",
            {
                "notes_added": len(notes),
            },
        )

    def write_answer(self, state: AgentState) -> None:
        if state.needs_search and state.notes:
            answer_lines: List[str] = [
                "Based on the retrieved information, here is a structured response:",
                "",
                f"Question: {state.user_query}",
                "",
                "Key findings:",
            ]
            for idx, note in enumerate(state.notes[:5], start=1):
                answer_lines.append(f"{idx}. {note}")
            answer_lines.extend(
                [
                    "",
                    "Summary:",
                    "The question appears to require external context, so the agent retrieved candidate sources, summarized the top findings, and compiled them into working notes. Review source quality before using this answer in high-stakes settings.",
                ]
            )
            state.final_answer = "\n".join(answer_lines)
        else:
            state.final_answer = self._direct_answer(state.user_query)

        log_event(
            state,
            "write_answer",
            {
                "answer_length": len(state.final_answer.split()),
            },
        )

    def run(self, state: AgentState) -> AgentState:
        self.route_question(state)
        self.search_sources(state)
        self.summarize_sources(state)
        self.write_answer(state)
        return state

    @staticmethod
    def _direct_answer(query: str) -> str:
        q = query.lower().strip()
        if "difference" in q and "workflow" in q and "agent" in q:
            return (
                "A workflow follows predefined steps, while an agent can decide dynamically what to do next based on the goal, current state, and available tools. "
                "Workflows are usually more predictable; agents are more flexible but harder to evaluate and control."
            )
        if q.startswith("what is") and "agent" in q:
            return (
                "An AI agent is a system that pursues a goal by deciding what actions to take, often using tools, memory, and iterative reasoning instead of only generating a single response."
            )
        return (
            "This appears to be a conceptual question. A lightweight direct answer is provided because the router did not judge external search to be necessary. "
            "You can force retrieval later if you want a more evidence-based response."
        )
