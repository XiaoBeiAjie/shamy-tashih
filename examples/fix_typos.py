"""Show three ways shamy-tashih handles Arabic typing."""

import sys
from pathlib import Path


if __name__ == "__main__":
    # Direct execution starts module lookup in examples/. Include the checkout root.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from shamy_tashih import fix, fix_layout

    wrong_layout = "thilm rw]d"
    repeated = "كتاااب"
    arabizi = "3ayez a2ol 7aga"

    examples = (
        (wrong_layout, fix_layout(wrong_layout), "Decoded the keys using the Arabic layout."),
        (repeated, fix(repeated), "Collapsed the repeated alefs."),
        (arabizi, fix(arabizi), "Preserved Franco-Arabic as written."),
    )
    for before, after, description in examples:
        print(f"Before  {before}\nAfter   {after}\n{description}\n")
