from pathlib import Path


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
    return [tuple(map(int, l.split(","))) for l in s.strip().split("\n")]


'''
Today we check if the sides of potential rectangles cut any actual outlines.
For some reason it works - the inputs seem to be friendly; otherwise, there must be a number of edge cases we do not consider.
E.g. a side ending on another outline would be considered a problem.
Potential optimisations: sort outlines by coordinates and much more.
'''
def solve(data, _) -> None:
    max_area = 0
    same_x = []
    same_y = []
    for i, point in enumerate(data):
        next_point = data[(i + 1) % len(data)]
        if point[0] == next_point[0]:
            same_x.append((point, next_point))
        else:
            same_y.append((point, next_point))
    for i, point1 in enumerate(data):
        for point2 in data[i + 2:]:
            if is_valid(point1, point2, same_x, same_y):
                max_area = max(max_area, get_area(point1, point2))
    print(max_area)

def check_vertical(point1, point2, same_y):
    for horizontal in same_y:
        hor_xs = horizontal[0][0], horizontal[1][0]
        hor_y = horizontal[0][1]
        px = point1[0]
        pys = point1[1], point2[1]
        if px > max(hor_xs) + 1 or px < min(hor_xs) - 1:
            continue
        if min(pys) < hor_y and max(pys) > hor_y:
            return False
    return True


def check_horizontal(point1, point2, same_x):
    for vertical in same_x:
        vert_ys = vertical[0][1], vertical[1][1]
        vert_x = vertical[0][0]
        py = point1[1]
        pxs = point1[0], point2[0]
        if py > max(vert_ys) + 1 or py < min(vert_ys) - 1:
            continue
        if min(pxs) < vert_x and max(pxs) > vert_x:
            return False
    return True


def is_valid(point1, point2, same_x, same_y):
    if not check_vertical(point1, (point1[0], point2[1]), same_y):
        return False
    if not check_vertical((point2[0], point1[1]), point2, same_y):
        return False
    if not check_horizontal(point1, (point2[0], point1[1]), same_x):
        return False
    if not check_horizontal((point1[0], point2[1]), point2, same_x):
        return False
    return True


def get_area(p1, p2):
    return (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)


if __name__ == "__main__":
    main()
