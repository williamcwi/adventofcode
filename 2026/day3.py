import os
from itertools import combinations
from collections import defaultdict

ROOT_DIR = os.path.abspath('./')
INPUT_DIR = os.path.join(ROOT_DIR, 'inputs')
FILE = 'foggy_forest'

input_file = os.path.join(INPUT_DIR,f'{FILE}.txt')
with open(input_file, 'r', encoding='UTF-8') as f:
    lines = f.read().splitlines()

p1 = 0
p2 = 0

rows = defaultdict(list)
trees = set()

for row, line in enumerate(lines):
    for col, char in enumerate(line):
        if char == '#':
            trees.add((row, col))
            rows[row].append(col)

for row, cols in rows.items():
    for a, b in combinations(cols, 2):
        d = abs(a - b)
        if (row + d, a) in trees and (row + d, b) in trees:
            p1 += 1

for a, b in combinations(trees, 2):
    dr = b[0] - a[0]
    dc = b[1] - a[1]

    rotations = [(-dc, dr), (dc, -dr)]

    for rr, rc in rotations:
        c = (a[0] + rr, a[1] + rc)
        d = (b[0] + rr, b[1] + rc)

        if c in trees and d in trees:
            p2 += 1
p2 //= 4

print(f'Part 1: {p1}\nPart 2: {p2}')