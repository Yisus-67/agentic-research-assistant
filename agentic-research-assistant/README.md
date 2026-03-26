# Agentic Research Assistant

A Python-based research agent that routes questions, decides when to use tools, stores short-term notes, logs its execution trace, and produces a structured final answer.

## Overview
This project implements a lightweight research assistant designed to explore basic agentic behavior:
- decide whether a question needs external search,
- retrieve candidate sources,
- summarize findings into working notes,
- generate a final answer,
- and export a trace of the execution.

## Why this is agentic
This is not just a static script or chatbot. The system:
- routes the task before acting,
- conditionally uses tools,
- maintains a shared task state,
- stores intermediate notes,
- and records execution steps for inspection.

## Architecture
Main flow:
1. Route the question
2. Decide whether search is needed
3. Retrieve candidate sources
4. Summarize source snippets
5. Store working notes
6. Generate final answer
7. Save trace

Core components:
- `state.py` → shared state container
- `agent.py` → orchestration logic
- `graph.py` → high-level workflow functions
- `tools/web_search.py` → lightweight search tool
- `tools/source_summarizer.py` → concise synthesis
- `tools/notes_store.py` → working-memory notes
- `utils/logger.py` → execution trace logging

## Project Structure
```text
agentic-research-assistant/
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
├── src/
├── docs/
├── evals/
├── examples/
└── tests/
```

## Setup
Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

Copy `.env.example` to `.env` if you want to configure defaults.

## Usage
Run the interactive app:

```bash
python -m src.main
```

Or run a single question directly:

```bash
python -m src.main --question "Compare current approaches to agent evaluation and identify three common failure modes."
```

Save a trace file:

```bash
python -m src.main --question "What is the difference between a workflow and an agent?" --trace-file traces/run1.json
```

## Example
Sample input and output are in `examples/`.

## Evaluation
A small evaluation dataset is included in `evals/eval_dataset.jsonl`.

Run evaluation:

```bash
python -m evals.run_evals
```

Metrics tracked:
- answer completeness (heuristic)
- source relevance (heuristic)
- unnecessary tool use
- hallucinated source rate (heuristic placeholder)
- latency

Results are written to `evals/results.csv`.

## Tests
Run tests with:

```bash
pytest
```

## Failure Modes
Known issues include:
- searching when it is not necessary,
- weak prioritization of sources,
- incomplete synthesis across multiple snippets,
- simplistic routing logic,
- no persistent memory.

See `docs/failure_modes.md`.

## Limitations
This is a deliberately lightweight educational/research prototype. Search is implemented via DuckDuckGo HTML results without deep page retrieval. Source quality filtering is minimal, and no persistent or user-specific memory is included.

## Future Work
- improve search and source ranking
- add better grounding and citation checks
- expand evaluation coverage
- add persistent memory
- integrate stronger planning and reflection loops
