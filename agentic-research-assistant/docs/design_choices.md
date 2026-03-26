# Design Choices

## Why only a few tools
The first version uses only three tools:
- `web_search`
- `notes_store`
- `source_summarizer`

This keeps the project understandable and easy to debug.

## Why short-term memory
Short-term memory is enough for a single-task research assistant. Persistent memory would add complexity before the core workflow is stable.

## Why trace logging
Trace logging supports failure analysis, evaluation, and debugging. It also makes the project look more serious and auditable.

## Why heuristic routing first
A heuristic router allows the workflow to run without depending on external LLM APIs. It can later be replaced by a model-based router.
