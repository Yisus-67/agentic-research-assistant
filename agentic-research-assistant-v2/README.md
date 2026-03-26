# Agentic Research Assistant v2

A structured Python project for a **single-agent research assistant** with:

- clear instructions
- a bounded execution loop
- tool use
- simple guardrails
- human escalation
- trace logging
- lightweight evaluation

## Why this version is stronger
This version is closer to a practical agent design than a simple script. It includes:

1. **Instructions** that define behavior and exit conditions
2. **Routing** to decide whether search is needed
3. **Tool use** for search, summarization, and report saving
4. **Guardrails** for risky requests and repeated failures
5. **Human intervention** when the agent should stop
6. **Execution traces** for inspection

## Project structure

```text
agentic-research-assistant-v2/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── agent.py
│   ├── state.py
│   ├── prompts/
│   │   ├── system_instructions.txt
│   │   └── policy_notes.txt
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── web_search.py
│   │   ├── summarizer.py
│   │   └── report_writer.py
│   └── utils/
│       ├── __init__.py
│       ├── logger.py
│       └── guardrails.py
├── docs/
│   ├── architecture.md
│   ├── design_choices.md
│   └── failure_modes.md
├── evals/
│   ├── eval_dataset.jsonl
│   └── run_evals.py
├── examples/
│   ├── example_questions.md
│   └── expected_behaviors.md
└── tests/
    ├── test_agent.py
    └── test_guardrails.py
```

## Install

```bash
pip install -r requirements.txt
```

## Run

```bash
python -m src.main
```

Or:

```bash
python -m src.main --question "What is the difference between a workflow and an agent?"
```

Save a trace:

```bash
python -m src.main --question "Compare current approaches to agent evaluation and identify three common failure modes." --trace-file traces/run1.json
```

Run the small evaluation set:

```bash
python evals/run_evals.py
```

## Notes
- This project uses a simple search prototype based on DuckDuckGo HTML and falls back to placeholder results if live retrieval fails.
- The planner is rule-based so the system stays easy to understand and explain.
- The structure is intentionally clean so you can improve it later with a real LLM planner.
