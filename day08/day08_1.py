seed = input().strip()[6:]
start = int(input().strip()[16:])
length = int(input().strip()[17:])

n = 1
while len(seed) < start + length:
    seed = seed + seed[n - 1: 2 * n - 1][::-1]
    n += 1

print(seed[start - 1 : start + length - 1])
