# Multi-Agent Code Review Assistant

A multi-agent AI pipeline built with **LangGraph** that reviews source code from three specialist perspectives and produces a structured report with execution analysis, a code review, and a personalised learning plan.

```
User submits code
        │
        ▼
   Orchestrator (LangGraph StateGraph)
        │
        ├──────────────────┬──────────────────┐
        ▼                  ▼                  │
 ExecutorAgent      ReviewerAgent             │
 Simulates          Bugs, style,              │
 execution &        security &                │
 catches errors     efficiency                │
        │                  │                  │
        └──────────┬────────┘                  │
                   ▼                           │
            TeacherAgent  ◄────────────────────┘
            Personalised learning plan
            from both reports
```

`ExecutorAgent` and `ReviewerAgent` run **in parallel**; `TeacherAgent` synthesises both reports.

---

## Project structure

```
code-review-agent/
├── code_review_agent/          # Package root
│   ├── __init__.py
│   ├── graph.py                # StateGraph definition and run_review() helper
│   └── utils/
│       ├── __init__.py
│       ├── state.py            # ReviewState TypedDict
│       ├── nodes.py            # Node functions (executor, reviewer, teacher)
│       └── prompts.py          # All LLM prompt templates
├── main.py                     # CLI entry point
├── pyproject.toml              # Dependencies & tooling config
├── .env.example                # Environment variable template
├── .gitignore
└── README.md
```

---

## Quickstart

### 1. Clone and install

```bash
git clone https://github.com/you/code-review-agent.git
cd code-review-agent
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

### 2. Set your API key

```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

### 3. Run the example

```bash
python main.py
```

Review a file:

```bash
python main.py --file path/to/script.py --language Python
```

Review inline code:

```bash
python main.py --code "def add(a,b): return a-b" --language Python
```

---

