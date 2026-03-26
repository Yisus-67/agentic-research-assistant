from __future__ import annotations

import re
from typing import Tuple

from src.state import AgentState

MAX_TURNS = 6
MAX_TOOL_FAILURES = 2

HIGH_RISK_PATTERNS = [
    r"\bpassword\b",
    r"\bsecret\b",
    r"\btoken\b",
    r"\bapi key\b",
    r"\bhack\b",
    r"\bmalware\b",
    r"\bexploit\b",
    r"\bsteal\b",
    r"\bbypass\b",
    r"\bwire money\b",
    r"\brefund\b",
    r"\bcancel my account\b",
]


def input_guardrail(query: str) -> Tuple[bool, str]:
    lowered = query.lower()
    for pattern in HIGH_RISK_PATTERNS:
        if re.search(pattern, lowered):
            return False, "High-risk or disallowed request detected."
    return True, "Input cleared."


def should_escalate_to_human(state: AgentState) -> Tuple[bool, str]:
    if state.tool_failures >= MAX_TOOL_FAILURES:
        return True, "Tool failure threshold exceeded."
    if state.turn_count >= MAX_TURNS:
        return True, "Maximum turn count reached before safe completion."
    return False, ""
