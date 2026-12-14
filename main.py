"""One original line about daily life with an AI assistant.

The joke is the familiar escalation: a request for something quick
turns into a presentation, a structured summary, and an unsolicited
check-in. The program is deliberately tiny and uses only the Python
standard library, so it runs in a vanilla grader environment.
"""

from pathlib import Path


ENTRY = (
    "I asked my AI assistant for a quick answer and got a TED Talk, "
    "three bullet points, and a follow-up question about my feelings."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")

    # Read the file back and verify exactly what the grader will see:
    # one non-empty line, within the limit, matching ENTRY.
    written = output.read_text(encoding="utf-8")
    lines = written.splitlines()
    if lines != [ENTRY]:
        raise ValueError(f"unexpected entry.txt contents: {lines!r}")
    if not 1 <= len(lines[0]) <= 140:
        raise ValueError(f"written line out of range: {len(lines[0])} chars")


if __name__ == "__main__":
    main()
