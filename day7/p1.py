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
    return s.strip().split("\n")


def solve(data, _) -> None:
    beams = {data[0].find("S")}
    split_count = 0 
    for line in data[1:]:
        new_beams = set()
        for beam in beams:
            match line[beam]:
                case ".":
                    new_beams.add(beam)
                case "^":
                    split_count += 1
                    new_beams.add(beam - 1)
                    new_beams.add(beam + 1)
        beams = new_beams
    print(split_count)


if __name__ == "__main__":
    main()
