from collections import Counter, defaultdict, deque

file = 'input.txt'
with open(file) as f:
    data = f.read().splitlines()[0]
# data = 'vvvvvv'

waypoints = deque(list('roygbv'))
distance = 0

for instruction in data:
    index = waypoints.index(instruction)
    distance += index
    waypoints.rotate(-index)
    if index == 0:  # account for jump to next waypoint of same color
        distance += len(waypoints)
print(f'Part 1: {distance}')

# not all waypoint colors might be present in the instructions
waypoints = deque(list('roygbv'))  # Reset to original start point r
unique_waypoints = set(data)
if 'r' in unique_waypoints:
    unique_waypoints.remove('r')  # skip the starting position r

delta = 0  # assume all steps are 6, then we need to determine the delta steps at switching colors
for _ in range(len(unique_waypoints)):
    index = 5  # largest step possible to change waypoint color
    while True:
        if waypoints[index] not in unique_waypoints:
            index -= 1
        else:
            unique_waypoints.remove(waypoints[index])
            delta += 6 - index
            waypoints.rotate(-index)
            break

print(f'Part 2: {len(data) * 6 - delta}')