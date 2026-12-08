import math

seed = input().strip()[6:]
start = int(input().strip()[16:])
length = int(input().strip()[17:])

def get_step(position):
    d = 1 + 8 * (position - len(seed))
    return math.ceil((1 + math.sqrt(d)) / 2) - 1


start = start + 100000000000000
password = ''
for pos in range(start, start + length):
    p = pos # 1 based
    while p > len(seed):
        step = get_step(p)
        step_end = len(seed) + step * (step + 1) // 2 # 1 base
        p = step + step_end - p
    password = password + seed[p - 1]

print(password)
