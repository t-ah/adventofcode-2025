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
    return [r.split("-") for r in s.strip().split(",")]


def solve(data, _) -> None:
    result = 0
    for start, end in data:
        i = int(start)
        end = int(end)
        while i <= end:
            if check(i):
                result += i
            i += 1
    print(result)


'''
Optimise here
'''
def check(i):
    n = str(i)
    for l in range(len(n) // 2):
        fragment = n[:l + 1]
        current = fragment
        while True:
            current += fragment
            if n == current:
                return True
            if len(current) > len(n):
                break
    return False



if __name__ == "__main__":
    main()
