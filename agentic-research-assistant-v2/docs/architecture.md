# Architecture

## Goal
Build a structured single-agent research assistant with:
- routing
- tool use
- bounded execution
- guardrails
- human escalation
- trace logging

## Main flow
1. Input guardrail
2. Route question
3. Decide next action
4. Use search if needed
5. Summarize retrieved results
6. Draft final answer
7. Save final report
8. Stop or escalate

## Why single-agent first
This keeps the design easier to evaluate, easier to explain, and easier to debug before adding multi-agent coordination.
