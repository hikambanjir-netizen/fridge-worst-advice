"""Your Fridge's Worst Advice — make.fun bounty entry.

Writes a single line of terrible advice from a smart fridge to its owner
into $MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when unset).

Pure standard library only.
"""

import os

LINE = (
    "The yogurt expired on Tuesday, but I kept it cold, "
    "so technically it is still Tuesday in here."
)

MAX_CHARS = 140


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(out_dir, "entry.txt")


def main():
    # Self-check: the entry must be exactly one line within the char limit.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    )
    path = output_path()
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read-back verification: what landed on disk must match exactly.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "read-back mismatch"
    assert written.count("\n") == 1, "entry.txt must hold exactly one line"
    print(f"Wrote {len(LINE)} chars to {path} (verified)")


if __name__ == "__main__":
    main()
