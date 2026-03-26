from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class AgentState:
    user_query: str
    instructions: str
    turn_count: int = 0
    needs_search: bool = False
    route_reason: str = ""
    search_results: List[Dict[str, str]] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)
    final_answer: str = ""
    done: bool = False
    escalated_to_human: bool = False
    human_reason: str = ""
    tool_failures: int = 0
    last_action: str = ""
    saved_report_path: str = ""
    trace: List[Dict[str, Any]] = field(default_factory=list)
