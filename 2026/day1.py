import os
from collections import Counter
from math import prod

ROOT_DIR = os.path.abspath('./')
INPUT_DIR = os.path.join(ROOT_DIR, 'inputs')
FILE = 'dusty_shed'

input_file = os.path.join(INPUT_DIR,f'{FILE}.txt')
with open(input_file, 'r', encoding='UTF-8') as f:
    lines = f.read().splitlines()

p1 = 0
p2 = 0

p1 = prod(int(id_) for id_, _ in Counter(lines).most_common(3))
p2 = prod(int(id_) for id_, _ in Counter(lines).most_common()[-3:])

print(f'Part 1: {p1}\nPart 2: {p2}')