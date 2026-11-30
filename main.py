#!/usr/bin/env python3
"""Your Fridge's Worst Advice — a one-line entry for make.fun.

The fridge, trying its honest best to help, offers its worst advice:
month-old leftovers are not a hazard, they are a science project.
"""

import os

LINE = "The leftovers have been in here since last month, but I labelled them 'science project', so legally nobody can throw them away — eat them for science."


def main():
    print(LINE)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
