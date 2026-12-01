import sys
from math import sqrt, prod
from pathlib import Path
from collections import defaultdict


'''
Today's challenge is: reading.
Solution has been optimised for time spent programming...
'''
def main():
    for file_name, n in [("p2-test.txt", 10), ("p2-input.txt", 1000)]:
        path = Path(__file__).parent / file_name
        if path.is_file():
            print(file_name)
            solve(format_input(read_input(path)), file_name, n)


def read_input(path: Path) -> str:
    with open(path) as f:
        return f.read()


def format_input(s: str):
    return [tuple(map(int, line.split(","))) for line in s.strip().split("\n")]


def solve(data, _, n) -> None:
    distances = set()
    for point in data:
        for other_point in data:
            if point == other_point:
                continue
            dist = distance(point, other_point)
            sorted_points = tuple(sorted([point, other_point]))
            distances.add((sorted_points[0], sorted_points[1], dist))
    sorted_distances = list(sorted(distances, key=lambda l: l[2]))

    network = defaultdict(set)
    relevant_points = set()
    for connection in sorted_distances[:n]:
        network[connection[0]].add(connection[1])
        network[connection[1]].add(connection[0])
        relevant_points.add(connection[0])
        relevant_points.add(connection[1])
    
    # if we could merge clusters, we could probably save some time
    for connection in sorted_distances[n:]:
        network[connection[0]].add(connection[1])
        network[connection[1]].add(connection[0])
        relevant_points.add(connection[0])
        relevant_points.add(connection[1])
        clusters = []
        current_points = set(relevant_points)
        while len(current_points) > 0:
            point = current_points.pop()
            cluster = {point}
            clusters.append(cluster)
            to_expand = set(network[point])
            while len(to_expand) > 0:
                expand_point = to_expand.pop()
                if expand_point in current_points:
                    current_points.remove(expand_point)
                if expand_point not in cluster:
                    cluster.add(expand_point)
                    to_expand = to_expand.union(network[expand_point])
        if len(clusters[0]) == len(data):
            print(connection[0][0] * connection[1][0])
            break


def distance(start, end):
    return sqrt(sum([pow(start[i] - end[i], 2) for i in (0, 1, 2)]))


if __name__ == "__main__":
    main()
