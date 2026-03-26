from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from src.state import AgentState


def log_event(state: AgentState, event: str, details: Dict[str, Any]) -> None:
    state.trace.append(
        {
            "turn": state.turn_count,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event": event,
            "details": details,
        }
    )


def save_trace(state: AgentState, filepath: str) -> None:
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)

    payload = {
        "user_query": state.user_query,
        "instructions": state.instructions,
        "turn_count": state.turn_count,
        "needs_search": state.needs_search,
        "route_reason": state.route_reason,
        "search_results_count": len(state.search_results),
        "notes": state.notes,
        "final_answer": state.final_answer,
        "done": state.done,
        "escalated_to_human": state.escalated_to_human,
        "human_reason": state.human_reason,
        "tool_failures": state.tool_failures,
        "saved_report_path": state.saved_report_path,
        "trace": state.trace,
    }

    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
