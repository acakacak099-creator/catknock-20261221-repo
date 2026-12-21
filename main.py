#!/usr/bin/env python3
"""Writes one funny line: the excuse my cat gave for knocking it over."""

import os

LINE = (
    "In my defense, the mug was sitting exactly where gravity wanted it, "
    "and I am but gravity's humble, unpaid intern — also, it started the staring contest."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
