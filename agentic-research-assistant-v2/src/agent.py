from __future__ import annotations

from pathlib import Path
from typing import Tuple

from src.state import AgentState
from src.tools.report_writer import save_report
from src.tools.summarizer import summarize_results
from src.tools.web_search import search_web
from src.utils.guardrails import input_guardrail, should_escalate_to_human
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
    "latest",
    "review",
    "papers",
    "studies",
    "trends",
}


def build_instructions() -> str:
    prompt_path = Path(__file__).resolve().parent / "prompts" / "system_instructions.txt"
    return prompt_path.read_text(encoding="utf-8").strip()


def needs_external_research(query: str) -> Tuple[bool, str]:
    q = query.lower().strip()
    has_search_hint = any(hint in q for hint in SEARCH_HINTS)
    is_long = len(q.split()) > 10
    conceptual_only = q.startswith("what is") or (
        "difference" in q and ("workflow" in q or "agent" in q)
    )

    if conceptual_only and not has_search_hint:
        return False, "Conceptual question; direct answer is likely sufficient."
    if has_search_hint or is_long:
        return True, "Question appears research-heavy or comparative."
    return False, "Search not clearly required."


def direct_answer(query: str) -> str:
    q = query.lower().strip()

    if "difference" in q and "workflow" in q and "agent" in q:
        return (
            "A workflow follows predefined steps, while an agent decides dynamically what to do next "
            "based on the goal, the current state, and available tools. Workflows are usually more "
            "predictable; agents are more flexible but harder to evaluate and control."
        )

    if q.startswith("what is") and "agent" in q:
        return (
            "An AI agent is a system that pursues a goal by choosing actions, often using tools, memory, "
            "and iterative reasoning instead of generating only a single response."
        )

    if "guardrail" in q:
        return (
            "A guardrail is a control mechanism that restricts or checks agent behavior, such as blocking "
            "unsafe requests, validating relevance, or escalating sensitive tasks to a human."
        )

    return (
        "This appears to be a conceptual question, so a direct answer was produced without external search. "
        "You can later replace the rule-based planner with an LLM-based one."
    )


class ResearchAgent:
    def __init__(self) -> None:
        self.instructions = build_instructions()

    def choose_next_action(self, state: AgentState) -> str:
        if state.escalated_to_human:
            return "human_intervention"
        if not state.needs_search and not state.final_answer:
            return "answer_directly"
        if state.needs_search and not state.search_results:
            return "search_web"
        if state.search_results and not state.notes:
            return "summarize_results"
        if state.notes and not state.final_answer:
            return "write_final_answer"
        if state.final_answer and not state.saved_report_path:
            return "save_report"
        return "human_intervention"

    def compose_final_answer(self, state: AgentState) -> str:
        lines = [
            "Structured research answer",
            "",
            f"Question: {state.user_query}",
            "",
            "Working notes:",
        ]
        for idx, note in enumerate(state.notes[:5], start=1):
            lines.append(f"{idx}. {note}")
        lines.extend(
            [
                "",
                "Summary:",
                "This answer was produced through a single-agent loop that routed the question, "
                "used search when needed, summarized findings into notes, and stopped once a "
                "final report was ready.",
            ]
        )
        return "\n".join(lines)

    def run(self, query: str) -> AgentState:
        state = AgentState(user_query=query, instructions=self.instructions)

        ok, reason = input_guardrail(query)
        log_event(state, "input_guardrail", {"passed": ok, "reason": reason})

        if not ok:
            state.escalated_to_human = True
            state.human_reason = reason
            state.final_answer = "Human intervention required: the request appears high-risk or disallowed."
            state.done = True
            log_event(state, "human_intervention", {"reason": reason})
            return state

        state.needs_search, state.route_reason = needs_external_research(query)
        log_event(
            state,
            "route_question",
            {"needs_search": state.needs_search, "reason": state.route_reason},
        )

        while not state.done:
            state.turn_count += 1

            escalate, escalation_reason = should_escalate_to_human(state)
            if escalate:
                state.escalated_to_human = True
                state.human_reason = escalation_reason
                state.final_answer = f"Human intervention required: {escalation_reason}"
                state.done = True
                log_event(state, "human_intervention", {"reason": escalation_reason})
                break

            action = self.choose_next_action(state)
            state.last_action = action
            log_event(state, "choose_action", {"action": action})

            if action == "answer_directly":
                state.final_answer = direct_answer(state.user_query)
                state.done = True
                log_event(state, "final_output", {"mode": "direct"})
                continue

            if action == "search_web":
                try:
                    state.search_results = search_web(state.user_query)
                    log_event(state, "tool_search_web", {"results_count": len(state.search_results)})
                except Exception as exc:
                    state.tool_failures += 1
                    log_event(state, "tool_failure", {"tool": "search_web", "error": str(exc)})
                continue

            if action == "summarize_results":
                try:
                    state.notes = summarize_results(state.search_results)
                    log_event(state, "tool_summarize_results", {"notes_count": len(state.notes)})
                except Exception as exc:
                    state.tool_failures += 1
                    log_event(state, "tool_failure", {"tool": "summarize_results", "error": str(exc)})
                continue

            if action == "write_final_answer":
                state.final_answer = self.compose_final_answer(state)
                log_event(state, "draft_final_answer", {"length_words": len(state.final_answer.split())})
                continue

            if action == "save_report":
                try:
                    state.saved_report_path = save_report(state.final_answer)
                    state.done = True
                    log_event(state, "tool_save_report", {"path": state.saved_report_path})
                except Exception as exc:
                    state.tool_failures += 1
                    log_event(state, "tool_failure", {"tool": "save_report", "error": str(exc)})
                continue

            state.escalated_to_human = True
            state.human_reason = "Agent selected human intervention."
            state.final_answer = "Human intervention required: the agent could not safely complete the task."
            state.done = True
            log_event(state, "human_intervention", {"reason": state.human_reason})

        return state
