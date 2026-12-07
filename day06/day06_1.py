import sys
import math

class Grid:
    def __init__(self):
        self.grid = dict()
        
    def add_connection(self, x, y):
        if x not in self.grid:
            self.grid[x] = set()
        if y not in self.grid:
            self.grid[y] = set()
        self.grid[x].add(y)
        self.grid[y].add(x)

    def size(self):
        return len(self.grid)

    def corners(self):
        return [x for x in self.grid if len(self.grid[x]) == 2]

    def is_corner(self, x):
        return len(self.grid[x]) == 2
     
    def n_steps(self, x, n):
        current = {x}
        reached = {x}
        for _ in range(n):
            new_lights = set()
            for c in current:
                new_lights.update(self.grid[c])
            new_lights = {v for v in new_lights if v not in reached}
            reached.update(new_lights)
            current = new_lights
        return current

grid = Grid()

for line in sys.stdin:
    v, neibours = line.split('-')
    neibours = [int(x) for x in neibours.split(',')]
    v = int(v)
    for n in neibours:
        grid.add_connection(v, n)

n_lights = grid.size()
width = int(math.sqrt(n_lights))
corners = grid.corners()

print(width)

c1 = corners[0]
print(c1)
diagonal1 = grid.n_steps(c1, width - 1)
print(diagonal1)
c2 = [c for c in diagonal1 if grid.is_corner(c)][0]
diagonal2 = grid.n_steps(c2, width - 1)
print(list(diagonal2.intersection(diagonal1))[0])
    
