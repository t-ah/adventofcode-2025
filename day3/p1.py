from pathlib import Path
import numpy as np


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
    result = 0
    for array_str in data:
        result += get_largest(array_str)
    print(result)


def get_largest(array_str):
    array = list(array_str)
    argmax = np.argmax(array)
    if argmax == len(array) - 1:
        first_arg = np.argmax(array[:-1])
        return int(array[first_arg] + array[argmax])
    second_arg = np.argmax(array[argmax + 1:])
    return int(array[argmax] + array[argmax + 1 + second_arg])


if __name__ == "__main__":
    main()
