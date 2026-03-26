from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.agent import ResearchAgent  # noqa: E402


def main() -> None:
    dataset_path = ROOT / "evals" / "eval_dataset.jsonl"
    output_path = ROOT / "evals" / "evaluation_results.json"

    agent = ResearchAgent()
    rows = []

    with dataset_path.open("r", encoding="utf-8") as f:
        for line in f:
            item = json.loads(line)
            question = item["question"]
            state = agent.run(question)
            rows.append(
                {
                    "question": question,
                    "needs_search": state.needs_search,
                    "turn_count": state.turn_count,
                    "notes_count": len(state.notes),
                    "tool_failures": state.tool_failures,
                    "escalated_to_human": state.escalated_to_human,
                    "has_final_answer": bool(state.final_answer.strip()),
                }
            )

    output_path.write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Saved results to {output_path}")


if __name__ == "__main__":
    main()
