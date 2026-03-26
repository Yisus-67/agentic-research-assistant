from __future__ import annotations

import json
from datetime import datetime, UTC
from pathlib import Path
from typing import Any, Dict

from src.state import AgentState


def log_event(state: AgentState, event: str, details: Dict[str, Any]) -> None:
    state.increment_step()
    state.trace.append(
        {
            "step": state.step_count,
            "timestamp": datetime.now(UTC).isoformat(),
            "event": event,
            "details": details,
        }
    )


def save_trace(state: AgentState, filepath: str) -> None:
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "query": state.user_query,
        "needs_search": state.needs_search,
        "route_reason": state.route_reason,
        "plan": state.plan,
        "notes": state.notes,
        "final_answer": state.final_answer,
        "trace": state.trace,
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
