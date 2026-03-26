# Architecture

## Goal
Build a lightweight research agent that can decide when to retrieve information, summarize relevant findings, and generate a final answer with traceability.

## Components

### 1. Router
Classifies the incoming query and decides whether search is necessary.

### 2. Web Search Tool
Retrieves candidate search results based on the user query.

### 3. Source Summarizer
Converts result snippets into compact working notes.

### 4. Notes Store
Maintains short-term working memory for the current task.

### 5. Writer
Builds the final answer using either direct reasoning or summarized notes.

### 6. Logger
Stores an execution trace to support inspection and debugging.

## Execution Flow
User Question → Router → Tool Use Decision → Retrieval → Summarization → Notes Memory → Final Answer → Trace Export

## Design Principle
Keep the first version small, understandable, and easy to evaluate before adding more tools or more complex agent behavior.
