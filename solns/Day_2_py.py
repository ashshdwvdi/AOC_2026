from utils.py_aoc import read_lines


DAY = 2


def solve(lines: list[str]) -> tuple[object, object]:
    program = lines[0]
    part_1 = perform(program)
    part_2 = perform(optimise(program))
    return part_1, part_2

# red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
colors = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
colors_optimised = {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def perform(program: str) -> int:
    dist = 0
    curr = colors["r"]

    for code in program:
        target = colors[code]
        dist += ((target - curr) % len(colors)) or len(colors)
        curr = target

    return dist

def optimise(program: str) -> str:
    return "".join(
        sorted(program, key=lambda code: colors_optimised.get(code, 0), reverse=True)
    )

if __name__ == "__main__":
    answer_1, answer_2 = solve(read_lines(DAY))
    print(f"Part 1: {answer_1}")
    print(f"Part 2: {answer_2}")
