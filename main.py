"""Write one 3 A.M. cat text to /output/entry.txt.

Angle: a deadpan security handover. The cat has done the classic
unexplained corner stare, counted to the minute, won the contest
against whatever is there, and clocks off by handing the shift
to the sleeping human. Payoff lands in the final clause.
"""

from pathlib import Path

ENTRY = (
    "update: stared at the empty corner for 11 minutes. "
    "it blinked first. your turn to watch it, i'm asleep now"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def validate(text: str) -> str:
    """Return text unchanged if it satisfies the one-line gate."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    return text


def main() -> None:
    text = validate(ENTRY)
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(text + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
