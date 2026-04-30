
from __future__ import annotations

import logging

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage

from code_review_agent.utils.prompts import (
    EXECUTOR_HUMAN,
    EXECUTOR_SYSTEM,
    REVIEWER_HUMAN,
    REVIEWER_SYSTEM,
    TEACHER_HUMAN,
    TEACHER_SYSTEM,
)
from code_review_agent.utils.state import ReviewState

logger = logging.getLogger(__name__)

_llm = ChatAnthropic(
    model="claude-sonnet-4-20250514",
    max_tokens=1024,
    temperature=0, 
)


def _invoke(system: str, human: str) -> str:
    """Call the LLM with a system + human message pair and return the text."""
    messages = [
        SystemMessage(content=system),
        HumanMessage(content=human),
    ]
    response = _llm.invoke(messages)
    return str(response.content)


def executor_node(state: ReviewState) -> dict:
    """Simulate code execution and return a runtime analysis report."""

    logger.info("ExecutorAgent: analysing runtime behaviour")
    try:
        report = _invoke(
            system=EXECUTOR_SYSTEM,
            human=EXECUTOR_HUMAN.format(
                language=state["language"],
                code=state["code"],
            ),
        )
        return {"executor_report": report}
    except Exception as exc:  # noqa: BLE001
        logger.error("ExecutorAgent failed: %s", exc)
        return {"error": f"ExecutorAgent error: {exc}"}


def reviewer_node(state: ReviewState) -> dict:
    """Review the code for bugs, style, security, and performance issues."""
    logger.info("ReviewerAgent: reviewing code quality")
    try:
        report = _invoke(
            system=REVIEWER_SYSTEM,
            human=REVIEWER_HUMAN.format(
                language=state["language"],
                code=state["code"],
            ),
        )
        return {"reviewer_report": report}
    except Exception as exc:  # noqa: BLE001
        logger.error("ReviewerAgent failed: %s", exc)
        return {"error": f"ReviewerAgent error: {exc}"}


def teacher_node(state: ReviewState) -> dict:
    """Synthesise both reports into a personalised learning plan."""
    logger.info("TeacherAgent: writing personalised learning plan")
    try:
        report = _invoke(
            system=TEACHER_SYSTEM,
            human=TEACHER_HUMAN.format(
                language=state["language"],
                code=state["code"],
                executor_report=state.get("executor_report") or "No report available.",
                reviewer_report=state.get("reviewer_report") or "No report available.",
            ),
        )
        return {"teacher_report": report}
    except Exception as exc:  # noqa: BLE001
        logger.error("TeacherAgent failed: %s", exc)
        return {"error": f"TeacherAgent error: {exc}"}
