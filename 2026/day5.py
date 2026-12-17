import os

ROOT_DIR = os.path.abspath('./')
INPUT_DIR = os.path.join(ROOT_DIR, 'inputs')
FILE = 'rhythmic_factory'

input_file = os.path.join(INPUT_DIR,f'{FILE}.txt')
with open(input_file, 'r', encoding='UTF-8') as f:
    lines = f.read().splitlines()

p1 = 0
p2 = 0

buttons = [button.strip('[]') for button in ' '.join(lines).split()]

def press_button(value, button):
    if button.isdigit():
        value = int(str(value) + button)
    elif button.startswith('*'):
        A = int(button[1:])
        value *= A
    elif button.startswith('/'):
        A = int(button[1:])
        value //= A
    elif '->' in button:
        A, B = button.split('->')
        value = int(str(value).replace(A, B))
    elif button == 'oct':
        value = int(format(value, 'o'))
    elif button == 'bksp':
        value //= 10

    return value

def search(buttons, max_presses=None, max_value=None):
    reachable = {0}
    current = {0}
    presses = 0

    while current:
        if max_presses is not None and presses >= max_presses:
            break

        next_values = set()

        for value in current:
            for button in buttons:
                result = press_button(value, button)

                if max_value is not None and result > max_value:
                    continue

                if result not in reachable:
                    next_values.add(result)

        reachable.update(next_values)
        current = next_values
        presses += 1

    return sum(reachable)

p1 = search(buttons, max_presses=3)
p2 = search(buttons, max_value=9999)

print(f'Part 1: {p1}\nPart 2: {p2}')