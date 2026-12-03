import sys
forest = [[j for j, x in enumerate(line.strip()) if x == '#'] for line in sys.stdin]
squares = 0
for i, trees in enumerate(forest):
    for top_left in trees:
        # check if (i, t) is a left-top angle
        for j in range(i, len(forest)):
            rights = [x for x in forest[j] if x > top_left]
            for r in rights:
                if (j + r - top_left < len(forest) and
                    top_left - j + i >=0 and
                    r - j + i in forest[j + r - top_left] and
                    top_left - j + i in forest[i + r - top_left]):
                    squares += 1
                    
        
print(squares)
