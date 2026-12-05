import itertools
from collections import defaultdict
from os import remove


def add(val):
    if display[0] == '0':
        display[0] = val
    else:
        display[0] = display[0] + val

def mul(val):
    display[0] = str(int(display[0]) * val)

def div(val):
    display[0] = str(int(display[0]) // val)

def replace(val_a, val_b):
    display[0] = display[0].replace(val_a, val_b)

def octonal():
    display[0] = oct(int(display[0]))[2:]

def remove():
    if len(display[0]) == 1:
        display[0] = '0'
    else:
        display[0] = display[0][:-1]

display = ['0',]
buttons = {'a': lambda: div(2),
           'b': lambda: replace('0', '1'),
           'c': lambda: replace('1', '9'),
           'd': remove,
           'e': lambda: mul(5),
           'f': lambda: add('2'),
           'g': lambda: add('9'),
           'h': lambda: mul(8),
           'i': octonal,}

# buttons = {'a': lambda: add('9'),
#            'b': lambda: mul(9),
#            'c': lambda: div(2),
#            'd': lambda: replace('1', '9'),
#            'e': octonal,
#            'f': remove,}

button_sequences = []
# Loop through lengths 1, 2, and 3

for p in itertools.product(buttons.keys(), repeat=3):
    # Join the tuple into a string (e.g., ('a', 'b', 'a') becomes 'aba')
    button_sequences.append(p)

numbers = set()
for s in button_sequences:
    display = ['0',]
    # print(f'--- {s} --- Start at {display[0]}')
    for b in s:
        buttons[b]()
        # print(f'After {b} --- {display[0]}')
        numbers.add(display[0])

print(f'Part 1: {sum(map(int, numbers))}')

next_numbers = ['0',]
all_numbers = set()
display = ['0',]

while len(next_numbers) > 0:
    display[0] = next_numbers.pop(0)
    all_numbers.add(display[0])
    for b in buttons.keys():
        val = display[0]
        buttons[b]()
        if display[0] not in all_numbers and display[0] not in next_numbers and len(display[0]) <= 4:
            next_numbers.append(display[0])
        display[0] = val
print(f'Part 2: {sum(map(int, all_numbers))}')