'''
SortedDict was quite nice to build the non-overlapping ranges.
'''
from pathlib import Path
from sortedcontainers import SortedDict


def main():
    for file_name in ["custom-test.txt", "p2-test.txt", "p2-input.txt"]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(file_name)
            solve(format_input(read_input(path)), file_name)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return s.strip().split("\n\n")


def solve(data, _) -> None:
    overlapping_ranges = [d.split("-") for d in data[0].split("\n")]
    ranges = SortedDict()  # let's try something new today
    for start_s, end_s in overlapping_ranges:
        start, end = int(start_s), int(end_s)
        insert_index = ranges.bisect_left(start)
        if start in ranges:
            ranges[start] = max(ranges[start], end)
            merge_right(ranges, insert_index)
            continue
        if insert_index == 0:
            ranges[start] = end
            merge_right(ranges, insert_index)
        else:
            ranges[start] = end
            merge_left(ranges, insert_index)

    # conincidentally, the over-engineered p1 makes this kind of easy
    result = sum([end - start + 1 for start, end in ranges.items()])
    print(result)


def check_contained(ranges, n):
    if n in ranges:
        return True
    index = ranges.bisect_left(n)
    if index == 0:
        return False
    start = ranges.keys()[index - 1]
    return n <= ranges[start]

'''
Merge range at given index with possible overlapping range(s) to the right.
'''
def merge_right(ranges, index):
    if index + 1 >= len(ranges):
        return
    keys = ranges.keys()
    start = keys[index]
    end = ranges[start]
    next_start = keys[index + 1]
    if next_start <= end:
        next_end = ranges[next_start]
        del ranges[next_start]
        ranges[start] = max(end, next_end)
        merge_right(ranges, index)


'''
Merge range at given index with possible overlapping range to the left (max. 1), then to the right recursively.
I.e., to the left, we find the exact range to merge with, while to the right, we eat potentially many existing ranges.
'''
def merge_left(ranges, index):
    if index - 1 < 0:
        return
    keys = ranges.keys()
    start = keys[index]
    end = ranges[start]
    prev_start = keys[index - 1]
    prev_end = ranges[prev_start]
    if prev_end >= start:
        del ranges[start]
        ranges[prev_start] = max(end, prev_end)
        merge_right(ranges, index - 1)
    else:
        merge_right(ranges, index)


if __name__ == "__main__":
    main()
