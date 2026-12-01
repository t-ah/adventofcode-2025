from pathlib import Path
from collections import defaultdict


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
    connections = defaultdict(set)
    for line in data:
        nodes = line.split()
        for node in nodes[1:]:
            connections[nodes[0][:-1]].add(node)
    print(count_paths("you", connections))


def count_paths(start, connections):
    if start == "out":
        return 1
    return sum([count_paths(n, connections) for n in connections[start]])


if __name__ == "__main__":
    main()
