"""One-line 3 A.M. cat text, assembled from counted evidence."""

from pathlib import Path

# The cat inventories its night's work before delivering the verdict.
EVIDENCE = (
    "6 hair ties",
    "1 bottle cap",
    "ur left earbud",
)
HIDING_PLACE = "under the fridge"
PAYOFF = "now we're both awake about it"


def compose() -> str:
    inventory = ", ".join(EVIDENCE[:-1]) + f" and {EVIDENCE[-1]}"
    return f"u up? i hid {inventory} {HIDING_PLACE}. {PAYOFF}"


def check(line: str) -> str:
    assert line.strip(), "entry must not be empty"
    assert "\n" not in line, "entry must be exactly one line"
    assert len(line) <= 120, f"entry is {len(line)} chars, cap is 120"
    return line


def deliver(line: str) -> None:
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    deliver(check(compose()))
