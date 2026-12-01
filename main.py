#!/usr/bin/env python3
"""Entrypoint: print the one-line pitch and write it to the output directory.

The bounty judge compares entries by the file /output/entry.txt, so this
program writes the pitch there (MAKEFUN_OUTPUT_DIR stands in for /output
outside the grader) as well as printing it.
"""
import os

PITCH = "Our waterproof towel repels 100% of water — and 100% of its purpose. Investors, picture a towel that never gets wet, never dries you, and never quits: that's not a flaw, that's the brand."

def main():
    print(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")

if __name__ == "__main__":
    main()
