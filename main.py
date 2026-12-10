"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os
from pathlib import Path

ENTRY = (
    "Write down the exact names, dates, and promises you're given today; "
    "tomorrow you'll trust that list after forgetting you made it."
)


def main() -> None:
    text = ENTRY + "\n"
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")

    written = out_path.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("read-back does not match the entry written")
    if not 1 <= len(written) <= 140 or not written.strip():
        raise ValueError("written entry fails the gate")


if __name__ == "__main__":
    main()
