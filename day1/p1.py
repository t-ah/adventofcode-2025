from pathlib import Path


def main():
    for file_name in ["p1-test.txt", "p1-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n")


def solve(data, _) -> None:
    current = 50
    counter = 0
    for instruction in data:
        direction = instruction[0]
        distance = int(instruction[1:])
        if direction == "L":
            distance *= -1
        current = (current + distance) % 100
        if current == 0:
            counter += 1
    print(counter)

if __name__ == "__main__":
    main()
