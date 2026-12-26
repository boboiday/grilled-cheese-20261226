#!/usr/bin/env python3
"""One-line grilled cheese recipe entry for make.fun."""

from pathlib import Path

ENTRY = (
    "Mayo the outsides of two sourdough slices, fill edge-to-edge with 60g "
    "grated sharp cheddar and Gruyere, then cook low in a dry pan 4 minutes "
    "a side, covered for the first 2, until lacy and molten."
)


def main() -> None:
    if len(ENTRY) > 200 or "\n" in ENTRY:
        raise ValueError("sourdough mayo sandwich line spilled past its covered-pan limit")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
