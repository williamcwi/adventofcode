import os
from collections import defaultdict

ROOT_DIR = os.path.abspath('./')
INPUT_DIR = os.path.join(ROOT_DIR, 'inputs')
FILE = 'perilous_pier'

input_file = os.path.join(INPUT_DIR,f'{FILE}.txt')
with open(input_file, 'r', encoding='UTF-8') as f:
    lines = f.read().splitlines()

p1 = 0
p2 = 0

for barcode in lines:
    for length in range(1, len(barcode) + 1):
        positions = defaultdict(set)

        for i, colour in enumerate(barcode):
            if colour == '?':
                continue

            pos = i % length
            positions[pos].add(colour)

        if all(len(colours) <= 1 for colours in positions.values()):
            p1 += length
            break

barcode = ''.join(lines)
known = [(i, colour) for i, colour in enumerate(barcode) if colour != '?']
for length in range(1, len(barcode) + 1):
    positions = {}

    for i, colour in known:
        pos = i % length
        if pos in positions and positions[pos] != colour:
            break
        positions[pos] = colour
    else:
        p2 = length
        break

print(f'Part 1: {p1}\nPart 2: {p2}')