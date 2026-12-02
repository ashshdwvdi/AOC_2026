from utils.py_aoc import read_lines


DAY = 1


def solve(lines: list[str]) -> tuple[object, object]:
    part_1 = commons(lines, True)
    part_2 = commons(lines, False)
    return part_1, part_2

def commons(lines: list[str], reverse: bool):
    counter = {}

    for val in lines:
        counter[int(val)] = 1 + counter.get(int(val), 0)

    most_commons = sorted(counter.values(), reverse=reverse)[0:3]
    final = 1

    for key,val in counter.items():
        if val in most_commons:
            final *= key
    return final if final != 1 else 0

if __name__ == "__main__":
    answer_1, answer_2 = solve(read_lines(DAY))
    print(f"Part 1: {answer_1}")
    print(f"Part 2: {answer_2}")
