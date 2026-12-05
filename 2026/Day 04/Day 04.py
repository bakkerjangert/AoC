def get_score(string: str) -> int:
    if len(set(string)) == 1 or (len(set(string)) == 2 and '?' in string):
        return 1
    for n in range(2, len(string) + 1):
        valid = True
        for c in range(n):
            substring = string[c::n]
            if substring.count('?') == len(substring):
                continue
            elif substring[0] == '?':
                substring = substring[1:].replace('?', '')
                if not len(set(substring)) == 1:
                    valid = False
            else:
                key = substring[0]
                val = substring.count('?') + substring.count(key)
                if not val == len(substring):
                    valid = False
        if valid:
            return n
    print(f'Warning: {string} does not have a solution!')
    return 0

file = 'input.txt'
file = 'aoc-2026-day-04-challenge-2.txt'
with open(file) as f:
    data = f.read().splitlines()

cost_pt1 = 0
for line in data:
    cost_pt1 += get_score(line)
print(f'Part 1: {cost_pt1}')

large_bar_code = ''
for line in data:
    large_bar_code += line
cost_pt2 = get_score(large_bar_code)
print(f'Part 2: {cost_pt2}')