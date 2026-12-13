#!/usr/bin/env python3
import os

LINE = "My AI coworker apologized, fixed nothing, and somehow got promoted to 'thought partner.'"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
