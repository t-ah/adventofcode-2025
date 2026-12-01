from pathlib import Path


def main():
    for file_name in ["p1-test.txt", "p1-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(file_name)
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return [tuple(map(int, l.split(","))) for l in s.strip().split("\n")]


def solve(data, _) -> None:
    max_area = 0
    for i, point in enumerate(data):
        for other_point in data[i + 1:]:
            max_area = max(max_area, get_area(point, other_point))
    print(max_area)


def get_area(p1, p2):
    return (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)


if __name__ == "__main__":
    main()
