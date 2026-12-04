from utils.py_aoc import read_lines


DAY = 3


def solve(lines: list[str]) -> tuple[object, object]:
    part_1 = find_squares(lines)
    part_2 = None
    return part_1, part_2

def print_board(board: list[str]):
    for line in board:
        print(line, end='\n')

def find_squares(board: list[str]) -> int:
    squares = 0
    rows = len(board)
    cols = len(board[0])
    
    for row in range(rows):
        for col in range(cols):
            if board[row][col] == "#":
                squares += possible_squares((row, col), board)

    return squares

def possible_squares(source, board: list[str]) -> int:
    x, y = source
    rows = len(board)
    cols = len(board[0])
    squares = set()

    def is_marked(point) -> bool:
        row, col = point
        return (
            0 <= row < rows
            and 0 <= col < cols
            and board[row][col] == "#"
        )

    # Find next point to check square
    for row in range(rows):
        for col in range(cols):
            if row == x and col == y:
                continue

            if board[row][col] == "#":
                row_diff = row - x
                col_diff = col - y

                # Rotating a side by 90 degrees gives the other two sides.
                for perpendicular in (
                    (-col_diff, row_diff),
                    (col_diff, -row_diff),
                ):
                    other_from = (x + perpendicular[0], y + perpendicular[1])
                    other_to = (row + perpendicular[0], col + perpendicular[1])
                    corners = ((x, y), (row, col), other_from, other_to)

                    if all(is_marked(corner) for corner in corners):
                        square = tuple(sorted(corners))

                        # Only the first corner owns this square; the set also
                        # prevents its two adjacent sides from counting it twice.
                        if square[0] == (x, y):
                            squares.add(square)

    return len(squares)

if __name__ == "__main__":
    answer_1, answer_2 = solve(read_lines(DAY))
    print(f"Part 1: {answer_1}")
    print(f"Part 2: {answer_2}")
