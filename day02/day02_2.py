from collections import Counter

pattern = "roygbv"

program = input().strip()
c = Counter(program)
distanse = sum([(c[x] - 1) * 6 for x in c]) + 6

used = [x for x in pattern if x in c if x != 'r']
pos = 0
for s in reversed(used):
    p = pattern.index(s)
    distanse += (p - pos) % 6
    pos = p
print(distanse)
