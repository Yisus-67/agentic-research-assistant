from src.graph import run_workflow


def test_direct_question_skips_search() -> None:
    state = run_workflow("What is an AI agent?")
    assert state.needs_search is False
    assert "AI agent" in state.final_answer or "agent" in state.final_answer.lower()


def test_research_question_adds_notes() -> None:
    state = run_workflow("Compare current approaches to agent evaluation and identify three common failure modes.")
    assert state.needs_search is True
    assert len(state.notes) >= 1
