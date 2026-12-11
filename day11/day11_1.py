import sys

def check(line, acc):
    parts = line.split(' if ')
    if len(parts) > 1:
        op = parts[1][4]
        x = int(parts[1][6:].strip())
        if op == '>':
            return acc > x
        return acc < x
    return True


def execute(operation, acc):
    x, op, y = operation.split()
    if x == 'acc':
        if op == '+': return acc + int(y)
        else: return acc - int(y)
    else:
        if op == '+': return acc + int(x)
        else: return int(x) - acc
        

acc = 2026
for line in sys.stdin:
    if not check(line, acc):
        continue
    operation = line.split(' if ')[0].strip()[6:]
    acc = execute(operation, acc)
print(acc)
