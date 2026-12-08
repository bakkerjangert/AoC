seed = 'nctkdbwv'
password_start = 1313
password_length = 16

seed = 'abcde'
password_start = 60
password_length = 8


step = 1
while len(seed) < password_length + password_start:
    seed += seed[step - 1: step - 1 + step][::-1]
    # print(f'Step {step}: {seed}')
    step += 1

print(f'Part 1: {seed[password_start - 1:password_start - 1 + password_length]}')

seed = 'nctkdbwv'
password_start = 1313 + 100000000000000
password_length = 16
#
# seed = 'abcde'
# password_start = 60 + 100000000000000
# password_length = 8

step, length = 1, len(seed)
while length < password_length + password_start:
    length += step
    step += 1
step -= 1 # last step not executed

# Assumption that password falls within last copied substring verified for both example and puzzle input
index_back_end = length - password_start - 1 - password_length
index_front_end = index_back_end + step + 1 # Somehow there is an off by 1 error, therefor + 1

step = 1
while len(seed) < index_front_end + password_length:
    seed += seed[step - 1: step - 1 + step][::-1]
    # print(f'Step {step}: {seed}')
    step += 1

print(f'Part 2: {seed[index_front_end: index_front_end + password_length][::-1]}')

#
#
# step, delta = 1, 0
# while len(seed) + delta < password_length + password_start:
#     seed = seed[1:] + seed[:1 + step][::-1]
#     print(step, seed)
#     step += 1
#     delta += step
#
#
# print(f'Part 1: {seed[password_start - delta - 1:password_start - delta - 1 + password_length]}')