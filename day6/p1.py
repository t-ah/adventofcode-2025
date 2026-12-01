from pathlib import Path
from math import prod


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
    return s.strip().split("\n")


def solve(data, _) -> None:
    number_lines = [[int(n) for n in line.split()] for line in data[:-1]]
    operators = data[-1].split()
    result = 0
    for i in range(len(operators)):
        numbers = [line[i] for line in number_lines]
        match operators[i]:
            case "+":
                result += sum(numbers)
            case "*":
                result += prod(numbers)
    print(result)


if __name__ == "__main__":
    main()
