from __future__ import annotations

import argparse

from src.agent import ResearchAgent
from src.utils.logger import save_trace


def parse_args():
    parser = argparse.ArgumentParser(description="Single-agent research assistant with guardrails.")
    parser.add_argument("--question", type=str, help="Question to answer.")
    parser.add_argument("--trace-file", type=str, help="Optional path to save execution trace.")
    return parser.parse_args()


def main():
    args = parse_args()
    question = args.question or input("Enter your research question: ").strip()

    agent = ResearchAgent()
    state = agent.run(question)

    print("\n=== INSTRUCTIONS ===\n")
    print(state.instructions)

    print("\n=== ROUTER DECISION ===\n")
    print(state.route_reason)

    print("\n=== FINAL ANSWER ===\n")
    print(state.final_answer)

    if state.notes:
        print("\n=== NOTES ===\n")
        for note in state.notes:
            print(f"- {note}")

    if state.saved_report_path:
        print("\n=== SAVED REPORT ===\n")
        print(state.saved_report_path)

    if state.escalated_to_human:
        print("\n=== HUMAN INTERVENTION ===\n")
        print(state.human_reason)

    print("\n=== TRACE ===\n")
    for item in state.trace:
        print(f"Turn {item['turn']}: {item['event']}")

    if args.trace_file:
        save_trace(state, args.trace_file)
        print(f"\nTrace saved to: {args.trace_file}")


if __name__ == "__main__":
    main()
