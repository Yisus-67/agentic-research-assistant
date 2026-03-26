from __future__ import annotations

from typing import Iterable

from src.state import AgentState


def add_notes(state: AgentState, notes: Iterable[str]) -> None:
    for note in notes:
        cleaned = note.strip()
        if cleaned:
            state.notes.append(cleaned)
