import sys
forest = [s.strip() for s in sys.stdin]
squares = 0
for i, line in enumerate(forest):
    trees = [j for j, x in enumerate(line) if x == '#']
    while trees:
        cur = trees.pop()
        for t in trees:
            if i + cur - t < len(forest) and '#' == forest[i + cur - t][cur] == forest[i + cur - t][t]:
                squares += 1

print(squares)
