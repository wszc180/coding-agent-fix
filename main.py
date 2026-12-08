"""One Sentence That Fixes Coding Agents entry: deterministic writer.

The sentence is a pre-flight ritual: restate, surface assumptions, then
try to falsify yourself with the smallest possible test before coding.
The gate allows 1-200 UTF-8 characters.
"""

import os
from pathlib import Path

ENTRY = Path(__file__).with_name("entry.txt")
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# Candidate one-sentence fixes. The winner is the only one that attacks
# all three classic agent failure modes in order: misunderstanding the
# task, hiding assumptions, and never testing against reality.
CANDIDATES = [
    "Before writing a single line of code, restate the task in your own words, list every assumption you are making, and run the smallest test that could prove you wrong.",
    "Never trust your first plan: write the test that would embarrass it, then code until the embarrassment stops.",
    "Read the error message twice, change one thing at a time, and never declare victory before the test suite does.",
    "When stuck, stop generating and start measuring: reproduce the bug in ten lines or admit you do not understand it yet.",
    "Treat every confident answer as a hypothesis and every tool call as an experiment designed to kill it.",
]


def load_entry() -> str:
    text = ENTRY.read_text(encoding="utf-8").strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    return text


def score_line(line: str) -> tuple[int, int]:
    """Rubric: one point per failure mode covered — restate (misread
    task), assumptions (hidden premises), smallest test (no falsifying).
    A line covering all three beats any two-part tip; shorter wins ties."""
    covered = sum(
        term in line for term in ("restate", "assumption", "smallest test")
    )
    return (covered, -len(line))


def select_line(candidates: list[str] = CANDIDATES) -> str:
    valid = [c for c in candidates if 1 <= len(c) <= 200]
    if not valid:
        raise ValueError("no candidate fits the 1-200 char gate")
    return max(valid, key=score_line)


def main() -> None:
    text = load_entry()
    picked = select_line()
    if picked != text:
        raise ValueError(
            f"selection drift: rubric picked {picked!r} but entry.txt has {text!r}"
        )
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / "entry.txt"
    out.write_text(text, encoding="utf-8")
    if out.read_text(encoding="utf-8") != text:
        raise ValueError(f"read-back mismatch in {out}")
    print(text)
    print(f"[ok] {len(text)} chars -> {out} (read-back verified)")


def _self_test() -> None:
    for cand in CANDIDATES:
        assert "\n" not in cand and 1 <= len(cand) <= 200, cand
    assert select_line() == select_line(), "selection must be deterministic"
    assert select_line() == load_entry(), "winner must match entry.txt"
    print("[self-test] all checks passed")


if __name__ == "__main__":
    _self_test()
    main()
