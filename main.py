#!/usr/bin/env python3
"""BTC Tomorrow: writes a one-sentence BTC/USD call to entry.txt."""
import os

ENTRY = (
    "Tomorrow BTC closes at $51,840 as spot ETF inflows and short covering "
    "above $50,000 squeeze thin offers into the weekly close."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and ENTRY.endswith(".")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
