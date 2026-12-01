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


def solve(data, _) -> None:
    beams = defaultdict(lambda: 0)
    beams[data[0].find("S")] = 1

    for line in data[1:]:
        new_beams = defaultdict(lambda: 0)
        for beam in beams:
            match line[beam]:
                case ".":
                    new_beams[beam] += beams[beam]
                case "^":
                    new_beams[beam - 1] += beams[beam]
                    new_beams[beam + 1] += beams[beam]
        beams = new_beams
    print(sum(beams.values()))


if __name__ == "__main__":
    main()
