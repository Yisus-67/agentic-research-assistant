from __future__ import annotations

import csv
import json
import time
from pathlib import Path

from src.graph import run_workflow


ROOT = Path(__file__).resolve().parent
DATASET = ROOT / "eval_dataset.jsonl"
RESULTS = ROOT / "results.csv"


def heuristic_unnecessary_tool_use(question: str, needs_search: bool) -> bool:
    short_conceptual = question.lower().startswith("what is") or "difference" in question.lower()
    return short_conceptual and needs_search


def heuristic_hallucinated_source_rate(notes_count: int) -> float:
    return 0.0 if notes_count > 0 else 0.5


def main() -> None:
    rows = []
    with DATASET.open("r", encoding="utf-8") as f:
        for line in f:
            item = json.loads(line)
            question = item["question"]
            start = time.perf_counter()
            state = run_workflow(question)
            latency = time.perf_counter() - start
            rows.append(
                {
                    "question": question,
                    "needs_search": state.needs_search,
                    "notes_count": len(state.notes),
                    "answer_word_count": len(state.final_answer.split()),
                    "latency_seconds": round(latency, 4),
                    "unnecessary_tool_use": heuristic_unnecessary_tool_use(question, state.needs_search),
                    "hallucinated_source_rate": heuristic_hallucinated_source_rate(len(state.notes)),
                }
            )

    with RESULTS.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved results to {RESULTS}")


if __name__ == "__main__":
    main()
