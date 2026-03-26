from __future__ import annotations

import argparse

from src.graph import run_workflow
from src.utils.logger import save_trace


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the Agentic Research Assistant.")
    parser.add_argument("--question", type=str, help="Question to answer.")
    parser.add_argument("--trace-file", type=str, help="Optional path to save execution trace.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    question = args.question or input("Enter your research question: ").strip()
    state = run_workflow(question)

    print("\n=== Final Answer ===\n")
    print(state.final_answer)

    if state.notes:
        print("\n=== Working Notes ===\n")
        for note in state.notes:
            print(f"- {note}")

    if args.trace_file:
        save_trace(state, args.trace_file)
        print(f"\nTrace saved to: {args.trace_file}")


if __name__ == "__main__":
    main()
