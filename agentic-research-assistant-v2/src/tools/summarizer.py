from __future__ import annotations

from typing import Dict, List


def summarize_results(results: List[Dict[str, str]], max_notes: int = 5) -> List[str]:
    notes: List[str] = []
    for result in results[:max_notes]:
        title = result.get("title", "Untitled source").strip()
        snippet = result.get("snippet", "").strip()
        url = result.get("url", "").strip()
        notes.append(f"{title}: {snippet} ({url})")
    return notes
