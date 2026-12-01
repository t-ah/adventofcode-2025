from pathlib import Path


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
    current = 50
    counter = 0
    for instruction in data:
        direction = instruction[0]
        distance = int(instruction[1:])
        
        # full rotations
        counter += distance // 100
        distance %= 100
        
        if direction == "L":
            distance *= -1

        # check if 0 reached one more time (only possible if we don't start at 0)
        if current == 0:
            current += distance
        else:
            current += distance
            if current > 99 or current <= 0:
                counter += 1
        current %= 100
    print(counter)

if __name__ == "__main__":
    main()
