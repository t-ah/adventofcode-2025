import re  # hello re my old friend
from pathlib import Path
from math import prod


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
    return s.split("\n")


def solve(data, _) -> None:
    result = 0
    operators = re.findall(r"[\+|\*]\s*", data[-1])
    lengths = [len(o) - 1 for o in operators]
    lengths[-1] += 1
    op_indices = [m.start() for m in re.finditer(r"\+|\*", data[-1])]
    op_indices.append(len(data[0]) + 1)
    for i in range(len(op_indices) - 1):
        start = op_indices[i]
        end = op_indices[i + 1] - 1
        numbers = []
        for col_i in range(start, end):
            numbers.append(int("".join([line[col_i] for line in data[:-1]])))
        if data[-1][start] == "+":
            result += sum(numbers)
        else:
            result += prod(numbers)
    print(result)


if __name__ == "__main__":
    main()
