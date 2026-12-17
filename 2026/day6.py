import os
from collections import defaultdict
from math import isqrt

ROOT_DIR = os.path.abspath('./')
INPUT_DIR = os.path.join(ROOT_DIR, 'inputs')
FILE = 'obscured_airfield'

input_file = os.path.join(INPUT_DIR,f'{FILE}.txt')
with open(input_file, 'r', encoding='UTF-8') as f:
    lines = f.read().splitlines()

p1 = 0
p2 = 0

graph = defaultdict(set)

for line in lines:
    light, neighbours = line.split('-')
    light = int(light)
    neighbours = list(map(int, neighbours.split(',')))

    graph[light].update(neighbours)
    for neighbour in neighbours:
        graph[neighbour].add(light)

corners = []
corners = [light for light, neighbours in graph.items() if len(neighbours) == 2]

def bfs(start):
    distances = {start: 0}
    current = {start}

    while current:
        next_lights = set()

        for light in current:
            for neighbour in graph[light]:
                if neighbour not in distances:
                    distances[neighbour] = distances[light] + 1
                    next_lights.add(neighbour)

        current = next_lights

    return distances

corner_distances = [bfs(corner) for corner in corners]

for light in graph:
    distances = [d[light] for d in corner_distances]

    if len(set(distances)) == 1:
        p1 = light
        break


n = isqrt(len(graph))

corner_a = corners[0]
dist_a = bfs(corner_a)

for corner in corners:
    if dist_a[corner] == n - 1:
        corner_b = corner
        break

dist_b = bfs(corner_b)

coords = {}
for light in graph:
    da = dist_a[light]
    db = dist_b[light]

    x = (da - db + n - 1) // 2
    y = (da + db - n + 1) // 2

    coords[light] = (x, y)

transformations = [
    lambda x, y: (x, y),
    lambda x, y: (-y, x),
    lambda x, y: (-x, -y),
    lambda x, y: (y, -x),
    lambda x, y: (-x, y),
    lambda x, y: (-y, -x),
    lambda x, y: (x, -y),
    lambda x, y: (y, x)
]

targets = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

for transform in transformations:
    x1, y1 = transform(*coords[1])

    dx = targets[1][0] - x1
    dy = targets[1][1] - y1

    def orient(light):
        x, y = transform(*coords[light])
        return (x + dx, y + dy)

    if orient(2) == targets[2] and orient(3) == targets[3]:
        p2 = orient(2026)
        break
else:
    raise ValueError('No matching orientation found')

print(f'Part 1: {p1}\nPart 2: {p2}')