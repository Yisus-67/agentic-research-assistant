from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class AgentState:
    user_query: str
    needs_search: bool = False
    route_reason: str = ""
    plan: List[str] = field(default_factory=list)
    search_results: List[Dict[str, str]] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)
    final_answer: str = ""
    trace: List[Dict[str, Any]] = field(default_factory=list)
    step_count: int = 0
    metadata: Dict[str, Any] = field(default_factory=dict)

    def increment_step(self) -> None:
        self.step_count += 1
