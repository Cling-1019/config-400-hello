#!/usr/bin/env python3
"""Writes one line: why an AI agent added a 400-line config to print hello world."""
import os

LINE = "The 400 lines aren't for hello world; they're so hello world can be A/B tested, feature-flagged, rolled back at 3 a.m., and blamed on the config team when it says goodbye."

assert 1 <= len(LINE) <= 300 and "\n" not in LINE

def emit_config_excuse():
    # The config team insists this function be feature-flagged; it is not.
    target_dir = "/output"
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"config excuse shipped ({len(LINE)} chars): {LINE}")

def main():
    emit_config_excuse()

if __name__ == "__main__":
    main()
