#!/usr/bin/env python3
import os
import sys

LINE = "500g shell-on shrimp, 50g butter, 3 garlic cloves: dry them, sear 90s/side in foaming butter, sliced garlic last 30s — snap, shells to suck, $35 bistro plate."


def main():
    target_dir = "/output"
    target_path = os.path.join(target_dir, "entry.txt")
    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        fallback_path = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
