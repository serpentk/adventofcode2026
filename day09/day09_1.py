import sys

mainboard = [line.strip() for line in sys.stdin]
for i in range(len(mainboard)):
    print(mainboard[i])

print('')

def position_factor(i, j):
    return i + 1 + 1000 * j

traces_map = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

def left_prohibited(i, j):
    if j == 0 or mainboard[i][j - 1] in ('#', '|', 'J', '7'): return {'-', 'J', '7'}
    if mainboard[i][j - 1] in ('F', 'L', '-'): return {'|', 'L', 'F'}
    return set()

def right_prohibited(i, j):
    if j == len(mainboard[0]) - 1 or mainboard[i][j + 1] in ('#', '|', 'L', 'F'): return {'-', 'F', 'L'}
    if mainboard[i][j + 1] in ('J', '7', '-'): return {'|', 'J', '7'}
    return set()

def top_prohibited(i, j):
    if i == 0 or mainboard[i - 1][j] in ('#', '-', 'J', 'L'): return {'|', 'J', 'L'}
    if mainboard[i - 1][j] in ('F', '7', '|'): return {'-', 'F', '7'}
    return set()

def bottom_prohibited(i, j):
    if i == len(mainboard) - 1 or mainboard[i + 1][j] in ('#', '-', 'F', '7'): return {'|', 'F', '7'}
    if mainboard[i + 1][j] in ('J', 'L', '|'): return {'-', 'J', 'L'}
    return set()


def print_time(i, j): # i, j are 0-based indices
    return position_factor(i, j) * traces_map[mainboard[i][j]] if mainboard[i][j] in traces_map else 0


fixed = 1
while fixed > 0:
    fixed = 0
    for i in range(len(mainboard)):
        for j in range(len(mainboard[0])):
            if mainboard[i][j] != '.':
                continue
            traces = set(traces_map)
            traces = traces - left_prohibited(i, j) - right_prohibited(i, j) - top_prohibited(i, j) - bottom_prohibited(i, j)
            if len(traces) == 1:
                mainboard[i] = mainboard[i][:j] + list(traces)[0] + mainboard[i][j + 1:]
                fixed += 1
    for i in range(len(mainboard)):
        print(mainboard[i])
    print('')



print(sum([print_time(i, j) for i in range(len(mainboard)) for j in range(len(mainboard[0]))]))


