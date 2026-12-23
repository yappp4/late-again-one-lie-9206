# SPDX-License-Identifier: MIT
"""Late Again: one excuse, written to the program harness output."""

import os
from pathlib import Path

LINE = (
    "Sorry — my bus app said '3 minutes away' for 19 minutes, "
    "so I arrived exactly one lie late."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        return Path(bot_dir) / "output"
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
