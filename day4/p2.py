from pathlib import Path
from grid import build_grid, neighbours_square


def main():
    for file_name in ["p2-test.txt", "p2-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n")


'''
Let's use our trusty friend grid.py from advent past.
'''
def solve(data, _) -> None:
    gx, gy, grid, all_positions = build_grid(data, ".", {"@"}, None)
    result = 0
    removed = True
    positions = all_positions["@"]
    while removed:
        removed = False
        next_positions = []
        for x, y in positions:
            if can_move(grid, x, y):
                result += 1
                removed = True
                grid[x, y] = "."
            else:
                next_positions.append((x, y))
        positions = next_positions
    print(result)


def can_move(grid, x, y):
    count = 0
    for nx, ny in neighbours_square(x, y):
        if grid[nx, ny] == "@":
            count += 1
            if count >= 4:
                return False
    return True

if __name__ == "__main__":
    main()
