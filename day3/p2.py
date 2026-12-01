from pathlib import Path
import numpy as np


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


def solve(data, _) -> None:
    result = 0
    for array_str in data:
        array = list(array_str)
        result += int(get_largest(array, 12))
    print(result)


def get_largest(array, digits, start=0):
    if digits == 0:
        return ""
    argmax = np.argmax(array[start : len(array) + 1 - digits])
    return array[start + argmax] + get_largest(array, digits - 1, start=start + argmax + 1)


if __name__ == "__main__":
    main()
