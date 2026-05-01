
from __future__ import annotations

import argparse
import logging
import sys
import textwrap
from pathlib import Path

from dotenv import load_dotenv

load_dotenv() 

from code_review_agent.graph import run_review 

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

EXAMPLE_CODE = textwrap.dedent("""\
    def find_duplicates(lst):
        duplicates = []
        for i in range(len(lst)):
            for j in range(i + 1, len(lst)):
                if lst[i] == lst[j] and lst[i] not in duplicates:
                    duplicates.append(lst[i])
        return duplicates

    result = find_duplicates([1, 2, 3, 2, 4, 3, 5])
    print(result)
""")


SECTION_WIDTH = 72


def _divider(title: str) -> str:
    pad = SECTION_WIDTH - len(title) - 3
    return f"\n{'─' * 2} {title} {'─' * max(pad, 2)}\n"


def print_results(state: dict) -> None:
    """Pretty-print all three agent reports to stdout."""
    if state.get("error"):
        print(f"\n⚠  Pipeline error: {state['error']}\n")
        return

    sections = [
        ("EXECUTOR AGENT — Runtime Analysis", state.get("executor_report")),
        ("REVIEWER AGENT — Code Review",      state.get("reviewer_report")),
        ("TEACHER AGENT — Learning Plan",     state.get("teacher_report")),
    ]

    print("\n" + "═" * SECTION_WIDTH)
    print("  CODE REVIEW REPORT")
    print("═" * SECTION_WIDTH)

    for title, content in sections:
        print(_divider(title))
        if content:
            print(content.strip())
        else:
            print("(no output)")

    print("\n" + "═" * SECTION_WIDTH + "\n")


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Multi-agent code review assistant powered by LangGraph.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
            examples:
              python main.py
              python main.py --file my_script.py --language Python
              python main.py --code "def f(x): return x*x" --language Python
        """),
    )
    parser.add_argument(
        "--code",
        type=str,
        default=None,
        help="Source code string to review (use quotes for multi-line code).",
    )
    parser.add_argument(
        "--file",
        type=Path,
        default=None,
        help="Path to a source file to review.",
    )
    parser.add_argument(
        "--language",
        type=str,
        default="Python",
        help="Programming language label (default: Python).",
    )
    return parser


def main() -> int:
    parser = build_arg_parser()
    args = parser.parse_args()

    if args.file:
        path: Path = args.file
        if not path.exists():
            print(f"Error: file not found — {path}", file=sys.stderr)
            return 1
        code = path.read_text(encoding="utf-8")
        logger.info("Reviewing file: %s (%d chars)", path, len(code))
    elif args.code:
        code = args.code
        logger.info("Reviewing inline code (%d chars)", len(code))
    else:
        logger.info("No input provided — running with built-in example code.")
        code = EXAMPLE_CODE

    logger.info("Starting review pipeline (language=%s)", args.language)
    result = run_review(code=code, language=args.language)
    print_results(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
