"""Input helpers shared by the Python solutions."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def input_path(day: int) -> Path:
    """Return the input path for an Advent of Code day."""
    return ROOT / "inputs" / f"Day_{day}.txt"


def read_lines(day: int) -> list[str]:
    """Read a day's input, removing only newline characters."""
    with input_path(day).open(encoding="utf-8") as input_file:
        return [line.rstrip("\r\n") for line in input_file]


def read_text(day: int) -> str:
    """Read a day's complete input and remove trailing newlines."""
    return input_path(day).read_text(encoding="utf-8").rstrip("\r\n")
