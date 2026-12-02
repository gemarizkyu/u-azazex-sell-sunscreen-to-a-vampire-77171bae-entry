"""Sell sunscreen to a vampire, in one line.

Writes a single original one-line sales pitch to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
The line is 174 characters, one line, inside the 1-199 gate.
"""

from pathlib import Path

SETUP = "Vampire dad, your kid's soccer game is at noon"
DETAIL = "and you've missed 400 of them."
PUNCH = "SPF 100: show up in daylight, uncrispy, with orange slices"
CLOSER = "eternity can wait on the sidelines."
EM_DASH = "\u2014"


def build_line() -> str:
    """Assemble the single sales line from its parts.

    Setup names the buyer outright (a vampire dad) and the daytime
    event he keeps missing; the detail makes the cost concrete (400
    missed games); the punch is the product doing the selling (SPF 100
    gets him there in daylight, uncrispy, playing his part on the
    sidelines); the closer lands the joke on eternity itself having
    to wait. No coffin, mirror or garlic joke: the angle is a parent
    who finally shows up, which is a reason to buy, not just a pun.
    """
    return f"{SETUP} {DETAIL} {PUNCH} {EM_DASH} {CLOSER}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_line()
    if not 1 <= len(line) <= 199:
        raise ValueError(f"sales line is {len(line)} characters, must be 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("sales line must be a single line")
    # On-subject guard: the sunscreen and the vampire must both be
    # unmistakable in the line, or it loses to any line that does sell.
    lowered = line.lower()
    if "spf" not in lowered or "vampire" not in lowered:
        raise ValueError("sales line must name both the sunscreen and the vampire")
    # Write exactly the sales line: no trailing newline, so the file
    # holds one line of 1-199 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
