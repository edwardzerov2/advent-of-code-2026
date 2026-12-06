from collections import defaultdict, deque
from itertools import product
from pathlib import Path


def parse_connections(manual: str):
    connections = defaultdict(set)
    for line in filter(str.strip, manual.splitlines()):
        source, neighbors = line.split("-")
        light = int(source)
        for neighbor in map(int, neighbors.split(",")):
            connections[light].add(neighbor)
            connections[neighbor].add(light)
    return connections

def distances_from(connections, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        light = queue.popleft()
        for neighbor in connections[light]:
            if neighbor not in distances:
                distances[neighbor] = distances[light] + 1
                queue.append(neighbor)
    if len(distances) != len(connections):
        raise ValueError("The manual describes disconnected lights.")
    return distances

def find_center(manual: str) -> int:
    connections = parse_connections(manual)
    corners = [light for light, links in connections.items() if len(links) == 2]
    if len(corners) != 4:
        raise ValueError("The manual must describe a grid with four corners.")
    distances = [distances_from(connections, corner) for corner in corners]
    centers = [light for light in connections if len({d[light] for d in distances}) == 1]
    if len(centers) != 1:
        raise ValueError("The grid must have exactly one central light.")
    return centers[0]

def find_position(manual: str, anchors: dict[int, tuple[int, int]], target: int):
    connections = parse_connections(manual)
    corners = [light for light, links in connections.items() if len(links) == 2]
    origin = distances_from(connections, corners[0])
    adjacent = min(corners[1:], key=origin.__getitem__)
    other = distances_from(connections, adjacent)
    # Distances to two adjacent corners recover both grid coordinates.
    points = {}
    for light in (*anchors, target):
        x = (origin[light] - other[light] + origin[adjacent]) // 2
        points[light] = (x, origin[light] - x)
    first = next(iter(anchors))
    for axis, sx, sy in product((0, 1), (1, -1), (1, -1)):
        dx = anchors[first][0] - sx * points[first][axis]
        dy = anchors[first][1] - sy * points[first][1 - axis]
        positioned = {
            light: (dx + sx * point[axis], dy + sy * point[1 - axis])
            for light, point in points.items()
        }
        if all(positioned[light] == point for light, point in anchors.items()):
            return positioned[target]
    raise ValueError("The anchor coordinates do not match the grid.")


if __name__ == "__main__":
    manual = Path(__file__).with_name("input.txt").read_text(encoding="utf-8")
    print(find_center(manual))
    print(*find_position(manual, {1: (47, 30), 2: (29, 59), 3: (56, 35)}, 2026), sep=",")
