#!/usr/bin/env python3

import sys
import typing

def save_data(file_name: str, content: str) -> None:
    if (file_name):
        file: typing.IO[str] = open(file_name, "w")
        print(f"Saving data to '{file_name}'")
        file.write(content)
        file.close()
        print(f"Data saved in file '{file_name}'")
    else:
        print("Not saving data")

def transform_data(content: str) -> str:
    lines: list[str] = content.splitlines(True)
    res: str = ""
    for line in lines:
        if (line.endswith("\n")):
            res += line[:-1] + "#\n"
        else:
            res += line + '#'

def main():
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        content: str = ""
        try:
            file: typing.IO[str] = open(sys.argv[1])
            print("---\n")
            content = file.read()
            print(content)
            if (not content.endswith("\n")):
                print("")
            print("---")
            file.close()
            print(f"File '{sys.argv[1]}' closed.")
        except OSError as e:
            print(f"[STDERR] Error opening file '{sys.argv[1]}': {e}",
                  file=sys.stderr, flush=True)
            return

        print("\nTransform data:\n---\n")
        print(content)
        if (not content.endswith("\n")):
            print("")
        print("---")
        print("Enter new file name (or empty): ", end="", flush=True)
        file_name: str = sys.stdin.readline().strip()
        try:
            save_data(file_name, content)
        except OSError as e:
            print(f"[STDERR] Error opening file '{file_name}': {e}",
                  file=sys.stderr, flush=True)
            print("Not saving data")


if __name__ == "__main__":
    if (len(sys.argv) != 2):
        print("Usage: ft_ancient_text.py <file>")
    else:
        main()
