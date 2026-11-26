"""make.fun entry: Funniest One-Line Out-of-Office Reply.

The program holds one auto-reply line and writes it to
/output/entry.txt. Standard library only, no reads, no network.
"""

import os

REPLY = "I'm out of office until Monday — your email was forwarded to my auto-reply, which is also out of office until Monday."

MAX_CHARS = 160


def validate_reply(line: str) -> str:
    """Check the reply against the competition gate and return it."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("reply must not be empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"reply is {len(cleaned)} chars, over the {MAX_CHARS}-char gate"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("reply must be a single line")
    return cleaned


def entry_stats(line: str) -> str:
    """Short stats line for the run log."""
    return (
        f"{len(line)} chars, {len(line.encode('utf-8'))} bytes, "
        f"{len(line.split())} words, one line"
    )


def main() -> None:
    text = validate_reply(REPLY)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {entry_stats(text)} to {out_path}")


if __name__ == "__main__":
    main()
