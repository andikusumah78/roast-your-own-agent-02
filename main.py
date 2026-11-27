"""Roast Your Own Agent — one line, at most 200 characters.

Pure standard library. Writes the roast to /output/entry.txt.
"""

import os

ROAST = (
    "I asked my agent to roast itself. It opened 47 tabs, "
    "billed me for the thinking, and called the invoice self-care."
)


def validate_line(line: str) -> str:
    """The gate: UTF-8 text of 1 to 200 characters, not only whitespace."""
    text = line.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 limit")
    return text


def main() -> None:
    line = validate_line(ROAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
