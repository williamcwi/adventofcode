import os
from collections import Counter

ROOT_DIR = os.path.abspath('./')
INPUT_DIR = os.path.join(ROOT_DIR, 'inputs')
FILE = 'fulminating_farmland'

input_file = os.path.join(INPUT_DIR,f'{FILE}.txt')
with open(input_file, 'r', encoding='UTF-8') as f:
    lines = f.read().splitlines()

p1 = 0
p2 = 0

pattern = 'roygbv'
current = 0

for colour in lines[0]:
    target = pattern.index(colour)
    distance = (target - current) % len(pattern)

    p1 += distance or len(pattern)
    current = target

counts = Counter(lines[0])
print(counts)
current = 0

for colour in pattern[0] + pattern[:0:-1]:
    if colour not in counts:
        continue

    target = pattern.index(colour)
    distance = (target - current) % len(pattern) or len(pattern)

    p2 += distance + (counts[colour] - 1) * len(pattern)
    current = target

print(f'Part 1: {p1}\nPart 2: {p2}')