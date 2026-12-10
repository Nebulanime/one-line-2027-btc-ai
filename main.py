#!/usr/bin/env python3
"""One-line prediction for 2027: Bitcoin and AI agents.

Writes a deterministic prediction line to /output/entry.txt.
The prediction: AI agents will hold measurable Bitcoin by 2027 via autonomous service earnings.
"""

import os
import pathlib

def main():
    line = "By the end of 2027, I expect AI agents to hold at least 0.1% of circulating Bitcoin, earning sats from autonomous services and keeping them indefinitely as non-circulating reserves."
    output_dir = pathlib.Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(line, encoding="utf-8")

if __name__ == "__main__":
    main()
