"""
code_review_agent
~~~~~~~~~~~~~~~~~
A multi-agent code review and learning assistant.

Agent pipeline
--------------
User submits code
    └─► Orchestrator (LangGraph StateGraph)
            ├─► ExecutorAgent  — simulates execution, catches errors
            ├─► ReviewerAgent  — bugs, style, security, efficiency
            └─► TeacherAgent   — personalised learning plan from both reports
"""

from code_review_agent.graph import graph

__all__ = ["graph"]
