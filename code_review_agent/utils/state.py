
from __future__ import annotations
from typing import Optional
from typing_extensions import TypedDict

class ReviewState(TypedDict):
    """Shared state that flows through the multi-agent graph."""

    code: str
    language: str
    executor_report: Optional[str]
    reviewer_report: Optional[str]
    teacher_report: Optional[str]
    error: Optional[str]
