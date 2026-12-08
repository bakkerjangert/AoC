import copy
from collections import defaultdict, Counter
from email.policy import default

file = 'input.txt'
# file = 'aoc-2026-day-04-challenge-2.txt'
with open(file) as f:
    data = f.read().splitlines()

connections = defaultdict(list)
for line in data:
    key = line.split('-')[0]
    values = line.split('-')[1].split(',')
    for v in values:
        connections[key].append(v)
        connections[v].append(key)

connections_pt2 = copy.deepcopy(connections)

while len(connections) > 1:
    edges = [key for key, value in connections.items() if len(value) <= 2]
    for key in edges:
        del connections[key]
        for k, value in connections.items():
            if key in value:
                value.remove(key)

for key, value in connections.items():
    print(f'Part 1: {key}')

# Assume rectangular (square?) grid
# Start at frist corner point (2 connections) as x,y = (0, 0)
# Do top row first
# Then loop for other rows checking for y - 1
connections = connections_pt2.copy()
node = None
for key, value in connections.items():
    if len(value) == 2:
        node = key
        break

node_coord, coord_node = dict(), dict()
x, y = 0, 0
node_coord[node] = (x, y)
coord_node[(x, y)] = node

end_of_row = False
while not end_of_row:
    x += 1
    for next_node in connections[node]:
        if len(connections[next_node]) <= 3 and next_node not in node_coord:
            node = next_node
            node_coord[node] = (x, y)
            coord_node[(x, y)] = node
            if len(connections[next_node]) == 2:
                end_of_row = True
            break

# first node of next row
x, y = 0, 1
x_max = max(coord[0] for coord in coord_node.keys())
node = [n for n in connections[coord_node[(x, y - 1)]] if n not in node_coord][0]
node_coord[node] = (x, y)
coord_node[(x, y)] = node


while True:
    x += 1
    for next_node in connections[node]:
        found = False
        if next_node in node_coord:
            continue
        for check_y in connections[next_node]:
            if check_y == coord_node[(x, y - 1)]:
                node = next_node
                node_coord[node] = (x, y)
                coord_node[(x, y)] = node
                # print(f'Added {node} at x = {x}, y = {y}')
                found = True
                break
        if found:
            break
    if x == x_max and len(connections[node]) > 2:
        x = 0
        node = [n for n in connections[coord_node[(0, y)]] if n not in node_coord][0]
        y += 1
        node_coord[node] = (x, y)
        coord_node[(x, y)] = node
    elif x == x_max:
        break  # break at last corner point

y_max = max(coord[1] for coord in coord_node.keys())
x_mid, y_mid = x_max // 2, y_max // 2
# print(f'Part 1: {coord_node[(x_mid, y_mid)]}')  # Check pt 1

# Check positions
flip_x = (node_coord['2'][0] - node_coord['1'][0]) != 29 - 47  # Puzzle description
flip_y = (node_coord['2'][1] - node_coord['1'][1]) != 59 - 30  # Puzzle description

flipped_node_coord = dict()
for k, v in coord_node.items():
    x, y = k
    if flip_x:
        x = x_max - x
    if flip_y:
        y = y_max - y
    flipped_node_coord[v] = (x, y)

dx, dy = 47 - flipped_node_coord['1'][0], 30 - flipped_node_coord['1'][1] # Hardcode values from puzzle description

shifted_node_coord = dict()
for k, v in flipped_node_coord.items():
    x, y = v
    shifted_node_coord[k] = (x + dx, y + dy)

print(f'Part 2: {shifted_node_coord["2026"][0]},{shifted_node_coord["2026"][1]}')



