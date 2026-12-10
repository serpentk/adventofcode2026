import sys

def process_region(region):
    robots = [(i, j) for i in range(len(region)) for j in range(len(region[0])) if region[i][j] == '@']
    s = 0
    for r in robots:
        reached = {r}
        current = {r}
        
        step = 0
        while not any([region[x][y] == 'S' for (x, y) in reached]):
            step += 1
            new_reached = set()
            for c in current:
                nbr = {(c[0] -1, c[1]), (c[0] +1, c[1]), (c[0], c[1] - 1), (c[0], c[1] + 1)}
                new_reached.update({(x, y) for (x, y) in nbr if region[x][y] in ('.', 'S') and (x, y) not in reached})
            reached.update(new_reached)
            current = new_reached
        s += step
        
    return s

regions_map = [line.strip() for line in sys.stdin]
res = 1
region_ends = [i for i, line in enumerate(regions_map) if len(line) == 0] + [len(regions_map)]
start = 0
for end in region_ends:
    res *= process_region(regions_map[start:end])
    start = end + 1

print(res)
                   


