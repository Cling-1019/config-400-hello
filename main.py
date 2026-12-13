#!/usr/bin/env python3
"""Writes one line: why an AI agent added a 400-line config to print hello world."""
import os

LINE = "The 400 lines aren't for hello world; they're so hello world can be A/B tested, feature-flagged, rolled back at 3 a.m., and blamed on the config team when it says goodbye."

assert 1 <= len(LINE) <= 300 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
