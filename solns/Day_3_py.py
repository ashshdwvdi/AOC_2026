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
    x = source[0]
    y = source[1]
    rows = len(board)
    cols = len(board[0])
    squares = 0
    row = x
    
    def can_form_square(source, next) -> bool:
        from_x = source[0]
        from_y = source[1]
        to_x = next[0]
        to_y = next[1]

        diff = to_y - from_y

        # straight squares
        down = (to_x + diff, to_y)
        down_left = (from_x + diff, from_y)


        if from_x < 0 or from_x >= rows or from_y < 0 or from_y >= cols or to_x < 0 or to_x >= rows or down[0] < 0 or down[0] >= rows or down[1] < 0 or down[1] >= cols or down_left[0] < 0 or down_left[0] >= rows or down_left[1] < 0 or down_left[1] >= cols:
            return False

        if board[from_x][from_y] == '#' and board[to_x][to_y] == '#' and board[down[0]][down[1]] == '#' and board[down_left[0]][down_left[1]] == '#':
            return True

        return False

    # Find next point to check square
    for col in range(y, cols):
        if row == x and col == y:
             continue

        if board[row][col] == "#":
            if can_form_square((x,y), (row, col)):
                squares += 1

    return squares

if __name__ == "__main__":
    answer_1, answer_2 = solve(read_lines(DAY))
    print(f"Part 1: {answer_1}")
    print(f"Part 2: {answer_2}")
