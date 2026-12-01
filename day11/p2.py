from pathlib import Path
from collections import defaultdict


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


# no loops etc. so we can do this the easy way (and a little bit of caching helps a lot)
def solve(data, _) -> None:
    connections = defaultdict(set)
    for line in data:
        nodes = line.split()
        for node in nodes[1:]:
            connections[nodes[0][:-1]].add(node)
    
    first_hop, second_hop = "dac", "fft"
    paths = count_paths("dac", "fft", connections, {})
    if paths == 0:
        first_hop, second_hop = "fft", "dac"
        paths = count_paths("fft", "dac", connections, {})
    start_paths = count_paths("svr", first_hop, connections, {})
    end_paths = count_paths(second_hop, "out", connections, {})
    print(start_paths * paths * end_paths)


def count_paths(start: str, goal: str, connections, cache):
    if start == goal:
        return 1
    if start in cache:
        return cache[start]
    r = sum([count_paths(n, goal, connections, cache) for n in connections[start]])
    cache[start] = r
    return r


if __name__ == "__main__":
    main()
