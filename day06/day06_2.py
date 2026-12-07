import sys
import math

class Grid:
    def __init__(self):
        self.connections = dict()
        self.coords = dict()
                
    def add_connection(self, x, y):
        if x not in self.connections:
            self.connections[x] = set()
        if y not in self.connections:
            self.connections[y] = set()
        self.connections[x].add(y)
        self.connections[y].add(x)

    def size(self):
        return len(self.connections)

    def width(self):
        return int(math.sqrt(self.size()))
    
    def corners(self):
        return [x for x in self.connections if len(self.connections[x]) == 2]

    def is_corner(self, x):
        return len(self.connections[x]) == 2

    def is_border(self, x):
        return len(self.connections[x]) <= 3
    
    def set_coords(self):
        corner = self.corners()[0]
        self.coords[corner] = (0, 0)
        n1, _ = self.connections[corner]
        cur = n1
        i = 1
        row = [corner]
        while not self.is_corner(cur):
            self.coords[cur] = (0, i)
            row.append(cur)
            i += 1
            cur = [n for n in self.connections[cur] if n not in self.coords and self.is_border(n)][0]
        self.coords[cur] = (0, i)
        row.append(cur)

        j = 1
        while j < self.width():
            newrow = []
            for i, x in enumerate(row):
                cur = [n for n in self.connections[x] if n not in self.coords][0]
                newrow.append(cur)
                self.coords[cur] = (j, i)
            row = newrow
            j += 1
  
grid = Grid()

for line in sys.stdin:
    v, neibours = line.split('-')
    neibours = [int(x) for x in neibours.split(',')]
    v = int(v)
    for n in neibours:
        grid.add_connection(v, n)

grid.set_coords()
print(grid.coords[1], grid.coords[2], grid.coords[3], grid.coords[2026])
