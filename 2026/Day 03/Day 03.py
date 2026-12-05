
file = 'input.txt'
# file = 'test.txt'
with open(file) as f:
    data = f.read().splitlines()

squares = 0
for x in range(len(data[0]) - 1):
    for y in range(len(data) - 1):
        if data[y][x] != '#':
            continue
        steps = min(len(data[0]) - x - 1, len(data) - y - 1)
        for val in range(steps):
            dxy = val + 1
            if data[y + dxy][x] == '#' and data[y][x + dxy] == '#' and data[y + dxy][x + dxy] == '#':
                squares += 1
print(f'Part 1: {squares}')

squares = 0
xmax, ymax = len(data[0]), len(data)
for x in range(len(data[0]) - 1):
    for y in range(len(data) - 1):
        if data[y][x] != '#':
            continue
        dx_max = len(data[0]) - x
        dy_max = len(data) - y
        for dx in range(1, dx_max): # use at least 1 dx for 2 x 2 square
            for dy in range(dy_max):
                x2, y2 = x + dx, y + dy
                x3, y3 = x2 - dy, y2 + dx
                x4, y4 = x3 - dx, y3 - dy
                if 0 <= x2 < xmax and 0 <= y2 < ymax and 0 <= x3 < xmax and 0 <= y3 < ymax and 0 <= x4 < xmax and 0 <= y4 < ymax:
                    if data[y2][x2] == '#' and data[y3][x3] == '#' and data[y4][x4] == '#':
                        squares += 1
print(f'Part 2: {squares}')