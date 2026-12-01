from pathlib import Path


def main():
    for file_name in ["p1-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(file_name)
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n\n")


# hrmm..
def solve(data, _) -> None:
    r = 0
    for line in data[-1].split("\n"):
        size = list(map(int, line.split(": ", 1)[0].split("x")))
        tiles = sum(map(int, line.split(": ", 1)[1].split()))
        if size[0] // 3 * size[1] // 3 >= tiles:
            r += 1
    print(r)


if __name__ == "__main__":
    main()
