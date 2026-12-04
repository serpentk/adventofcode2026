import sys

def check(code, n):
    for i in range (n):
        ith = [x for j, x in enumerate(code) if j % n == i]
        symbols = set(s for s in ith if s != '?')
        if len(symbols) > 1:
            return False
    return True

def count_instructions(code):
    for i in range(1, len(code)):
        if check(code, i):
            return(i)
    return len(code)

print(sum([count_instructions(line.strip())for line in sys.stdin]))
    
