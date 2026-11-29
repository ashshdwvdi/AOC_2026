#!/usr/bin/env python3
"""Create an Advent of Code solution and its empty input file."""

from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
LANGUAGES = {"py", "go", "swift"}


def python_template(day: int) -> str:
    return f'''from utils.py_aoc import read_lines


DAY = {day}


def solve(lines: list[str]) -> tuple[object, object]:
    part_1 = None
    part_2 = None
    return part_1, part_2


if __name__ == "__main__":
    answer_1, answer_2 = solve(read_lines(DAY))
    print(f"Part 1: {{answer_1}}")
    print(f"Part 2: {{answer_2}}")
'''


def go_template(day: int) -> str:
    return f'''package main

import (
\t"fmt"
\t"log"

\t"aoc2026/utils"
)

const day = {day}

func solve(lines []string) (any, any) {{
\tvar part1 any
\tvar part2 any
\treturn part1, part2
}}

func main() {{
\tlines, err := utils.ReadLines(day)
\tif err != nil {{
\t\tlog.Fatal(err)
\t}}
\tpart1, part2 := solve(lines)
\tfmt.Printf("Part 1: %v\\n", part1)
\tfmt.Printf("Part 2: %v\\n", part2)
}}
'''


def swift_template(day: int) -> str:
    return f'''import Foundation

func solve(_ lines: [String]) -> (Any?, Any?) {{
    let part1: Any? = nil
    let part2: Any? = nil
    return (part1, part2)
}}

@main
enum Day{day} {{
    static func main() throws {{
        let (part1, part2) = solve(try readLines(day: {day}))
        print("Part 1: \\(part1 ?? "not solved")")
        print("Part 2: \\(part2 ?? "not solved")")
    }}
}}
'''


TEMPLATES = {"py": python_template, "go": go_template, "swift": swift_template}


def create(day: int, language: str) -> None:
    if day < 1 or day > 12:
        raise ValueError("day must be between 1 and 12")

    filename = f"Day_{day}_{language}.{language}"
    if language == "go":
        # Every Go executable needs a separate package directory.
        solution = ROOT / "solns" / f"Day_{day}_go" / filename
    else:
        solution = ROOT / "solns" / filename
    input_file = ROOT / "inputs" / f"Day_{day}.txt"
    solution.parent.mkdir(parents=True, exist_ok=True)
    input_file.parent.mkdir(exist_ok=True)

    if solution.exists():
        print(f"kept existing {solution.relative_to(ROOT)}")
    else:
        solution.write_text(TEMPLATES[language](day), encoding="utf-8")
        print(f"created {solution.relative_to(ROOT)}")

    input_file.touch(exist_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=int)
    parser.add_argument("language", choices=sorted(LANGUAGES))
    args = parser.parse_args()
    if not 1 <= args.day <= 12:
        parser.error("day must be between 1 and 12")
    create(args.day, args.language)


if __name__ == "__main__":
    main()
