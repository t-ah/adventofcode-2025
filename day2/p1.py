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
    return [r.split("-") for r in s.strip().split(",")]


def solve(data, _) -> None:
    result = 0
    for start, end in data:
        i = int(start)
        end = int(end)
        while i < end:
            n = str(i)
            if len(n) % 2 == 1:
                i += 1
                continue
            half = n[:len(n) // 2]
            assembled = int(half + half)
            if assembled < i or assembled > end:
                i += 1
                continue
            result += assembled
            i = assembled + 1
    print(result) # 19051104297 too low


if __name__ == "__main__":
    main()
