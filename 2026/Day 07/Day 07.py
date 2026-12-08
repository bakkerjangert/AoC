from matplotlib import pyplot as plt

file = 'input.txt'
# file = 'aoc-2026-day-04-challenge-2.txt'
with open(file) as f:
    data = f.read().splitlines()

points = dict()
length = None
while len(data) != length:
    length = len(data)
    for l in data[:]:
        if 'at' in l:
            point, x, y = l.split(' ')[0], int(l.split(' ')[-1].split(',')[0]), int(l.split(',')[1])
            points[point] = (x, y)
            data.remove(l)
        elif 'from' in l:
            point, x, y = l.split(' ')[0], int(l.split(' ')[2].split(',')[0]), int(l.split(',')[1].split(' ')[0])
            to_point = l.split(' ')[-1]
            if to_point in points:
                points[point] = (points[to_point][0] + x, points[to_point][1] + y)
                data.remove(l)
            elif point in points:
                points[to_point] = (points[point][0] - x, points[point][1] - y)
                data.remove(l)
        elif 'between' in l:
            between_1, between_2 = l.split(' ')[-3], l.split(' ')[-1]
            if between_1 in points and between_2 in points:
                point = l.split(' ')[0]
                points[point] = ((points[between_1][0] + points[between_2][0]) // 2, (points[between_1][1] + points[between_2][1]) // 2)
                data.remove(l)
x, y = points['SHOVEL']
print(f'Part 1: {x},{y}')

print(f'Instructions left = {len(data)}')

# Focus on between
# chained points, connected or not connected to grid
connected_chains = []  # start in grid, node, end node unconnected
open_chains = [] # both ends unconnected

for l in data[:]:
    if 'between' in l:
        point = l.split(' ')[0]
        between_1, between_2 = l.split(' ')[-3], l.split(' ')[-1]
        start_point = between_1 if between_1 in points else between_2 if between_2 in points else None
        if start_point:
            end_point = between_1 if start_point == between_2 else between_2
            connected_chains.append((start_point, point, end_point))
            data.remove(l)
        else:
            open_chains.append((between_1, point, between_2))
            data.remove(l)

# Focus on from

connected_points = []  # [n_s, n_e, (dx, dy)]
l = data.pop(0)
point, x, y = l.split(' ')[0], int(l.split(' ')[2].split(',')[0]), int(l.split(',')[1].split(' ')[0])
to_point = l.split(' ')[-1]
chains.append([point, to_point, (x, y)])

while True:
    length = len(data)
    for l in data[:]:
        point, x, y = l.split(' ')[0], int(l.split(' ')[2].split(',')[0]), int(l.split(',')[1].split(' ')[0])
        to_point = l.split(' ')[-1]
        for c in chains[-1]:
            pass
            # if chains[-1][0] == point:
            #     chains[-1].insert(([to_point, point, (-x, -y)])
        #     data.remove(l)
        # elif chains[-1][1] == point:
        #     chains[-1].append([point, point, (-x, -y)])






