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
    result = 0
    for line in data:
        elements = line.split()
        goal = tuple([True if char == "#" else False for char in elements[0][1:-1]])
        buttons = [list(map(int, e[1:-1].split(","))) for e in elements[1:-1]]
        result += fewest_presses(goal, buttons)
    print(result)


def fewest_presses(goal, buttons):
    counter = 0
    states = {tuple(len(goal) * [False])}
    while True:
        counter += 1
        new_states = set()
        for state in states:
            for button in buttons:
                new_state = list(state)
                for index in button:
                    new_state[index] = not new_state[index]
                new_state = tuple(new_state)
                if new_state == goal:
                    return counter
                new_states.add(new_state)
        states = new_states


if __name__ == "__main__":
    main()
