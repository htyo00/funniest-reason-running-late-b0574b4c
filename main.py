"""One-line entry: the funniest reason for running late today.

Writes the excuse to /output/entry.txt (MAKEFUN_OUTPUT_DIR overrides the
directory for local runs). Standard library only, no network.
"""
import os
from pathlib import Path

LINE = "Sorry I'm late: my cat sat on my shoes, made eye contact, and filed a formal objection to me leaving."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
