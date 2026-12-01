from pathlib import Path
from scipy.optimize import linprog  # it's the most wonderful time of the year


def main():
    for file_name in ["p2-test.txt", "p2-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(file_name)
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n")


def solve(data, _) -> None:
    result = 0
    for line in data:
        elements = line.split()
        goal = [int(n) for n in elements[-1][1:-1].split(",")]
        buttons = [list(map(int, e[1:-1].split(","))) for e in elements[1:-1]]
        result += fewest_presses(goal, buttons)
    print(int(result))


def fewest_presses(goal, buttons):
    c = len(buttons) * [1]
    a_eq = [[1 if i in btn else 0 for btn in buttons] for i in range(len(goal))]
    res = linprog(c, A_eq=a_eq, b_eq=goal, integrality=c)
    return sum(res.x)


if __name__ == "__main__":
    main()
