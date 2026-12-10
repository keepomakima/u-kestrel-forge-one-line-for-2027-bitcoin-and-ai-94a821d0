"""One line for 2027: Bitcoin and AI.

Writes the forecast entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only. Byte-identical, deterministic output.
"""

import os

ENTRY = "I'd put it at 65%: by December 2027, an AI agent will earn its first Bitcoin selling work to another agent, and neither side of the deal will be human."


def validate_entry(text: str) -> str:
    """Check the entry before writing: one line, 1-200 chars, ASCII-safe.

    Returns the validated text unchanged. Raises ValueError on any
    violation so a bad entry fails loudly instead of being submitted.
    """
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.startswith("I'd put it at "):
        raise ValueError("entry must open with the stated probability")
    if "Bitcoin" not in text or "agent" not in text:
        raise ValueError("entry must name Bitcoin and an agent")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate_entry(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    with open(tmp, "rb") as f:
        if f.read() != data:
            raise ValueError("read-back mismatch")
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
