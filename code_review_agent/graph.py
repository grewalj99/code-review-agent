
from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from code_review_agent.utils.nodes import executor_node, reviewer_node, teacher_node
from code_review_agent.utils.state import ReviewState

builder = StateGraph(ReviewState)

builder.add_node("executor", executor_node)
builder.add_node("reviewer", reviewer_node)
builder.add_node("teacher", teacher_node)

builder.add_edge(START, "executor")
builder.add_edge(START, "reviewer")

builder.add_edge("executor", "teacher")
builder.add_edge("reviewer", "teacher")

builder.add_edge("teacher", END)

graph = builder.compile()


def run_review(code: str, language: str = "Python") -> ReviewState:
    initial_state: ReviewState = {
        "code": code,
        "language": language,
        "executor_report": None,
        "reviewer_report": None,
        "teacher_report": None,
        "error": None,
    }
    return graph.invoke(initial_state) 
