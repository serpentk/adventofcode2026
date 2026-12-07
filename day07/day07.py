import sys
import sympy
locations = dict()
rules = set()

def get_locations(rule):
    v, rest = rule.split(' is ')
    locs = [v]
    if 'between' in rest:
        locs.extend(rest.split('between ')[1].split(' and '))
    elif 'from' in rest:
        locs.append(rest.split()[-1])
    return locs
        
symbols = set()
for rule in sys.stdin:
    rule = rule.strip()
    locs = get_locations(rule)
    for s in locs:
        symbols.add(s + '0')
        symbols.add(s + '1')
    rules.add(rule)

symbols = list(symbols)
variables = sympy.symbols(' '.join(symbols))
eqs = []
for r in rules:
    locs = get_locations(r)
    if 'at' in r:
        x, y = [int(v) for v in r.split(' is at ')[1].split(',')]
        eqs.append(sympy.Eq(variables[symbols.index(locs[0] + '0')], x))
        eqs.append(sympy.Eq(variables[symbols.index(locs[0] + '1')], y))
    elif 'from' in r:
        x, y = [int(v) for v in r.split()[2].split(',')]
        eqs.append(sympy.Eq(variables[symbols.index(locs[0] + '0')] - variables[symbols.index(locs[1] + '0')], x))
        eqs.append(sympy.Eq(variables[symbols.index(locs[0] + '1')] - variables[symbols.index(locs[1] + '1')], y))
    else:
        eqs.append(sympy.Eq(2 * variables[symbols.index(locs[0] + '0')] - variables[symbols.index(locs[1] + '0')] - variables[symbols.index(locs[2] + '0')], 0))
        eqs.append(sympy.Eq(2 * variables[symbols.index(locs[0] + '1')] - variables[symbols.index(locs[1] + '1')] - variables[symbols.index(locs[2] + '1')], 0))
result = sympy.solve(eqs, variables)

print(result[variables[symbols.index('SHOVEL0')]], result[variables[symbols.index('SHOVEL1')]])
print(result[variables[symbols.index('X0')]], result[variables[symbols.index('X1')]])
