"""Entry for make.fun bounty: The Funniest One-Line Text From Your Alarm
Clock After the Fifth Snooze.

Writes the one-line text to /output/entry.txt.
"""
import os

ENTRY = (
    "Chris, your replacement is drinking from your mug; Mrs. Alvarez "
    "hired him at snooze three, and the fern already leans toward him."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read-back guard: the gate is one line under 140 characters.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) < 140, f"entry is {len(written)} chars, gate is under 140"
    assert written.strip(), "entry must not be only whitespace"


if __name__ == "__main__":
    main()
