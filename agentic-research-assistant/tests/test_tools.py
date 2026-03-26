from src.tools.source_summarizer import summarize_results
from src.tools.web_search import fallback_results


def test_fallback_results_return_items() -> None:
    results = fallback_results("test query", 2)
    assert len(results) == 2
    assert all("title" in item for item in results)


def test_summarizer_returns_notes() -> None:
    results = [
        {"title": "A", "snippet": "snippet", "url": "https://example.com"},
    ]
    notes = summarize_results(results)
    assert len(notes) == 1
    assert "snippet" in notes[0]
