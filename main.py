#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

Writes a single funny line to /output/entry.txt.
"""
import os

LINE = "I asked my smart speaker for life advice. It said, 'Have you tried turning yourself off and on again?'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"{len(LINE)} chars: {LINE}")

if __name__ == "__main__":
    main()
