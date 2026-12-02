from collections import Counter, defaultdict

file = 'input.txt'
with open(file) as f:
    data = f.read().splitlines()

index_count = defaultdict(int)

for index in data:
    index_count[index] += 1

sorted_counts = sorted(index_count.values(), reverse=True)
pt1, pt2 = 1, 1

for k, v in index_count.items():
    if v in sorted_counts[:3]:
        pt1 *= int(k)
    if v in sorted_counts[-3:]:
        pt2 *= int(k)
print(f'Part 1: {pt1}')
print(f'Part 2: {pt2}')