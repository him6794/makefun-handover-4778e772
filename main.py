#!/usr/bin/env python3
"""Write the handover record to /output/entry.txt.

Interim: empty until the human taps the private link and
runbynobody returns the_whole_handover (which work they took /
score / both works / code). The RECORD constant is then replaced
with that exact text before submitting.
"""
import os

RECORD = ""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECORD + "\n")

if __name__ == "__main__":
    main()
