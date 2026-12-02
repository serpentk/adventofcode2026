def next_position(current, positions):
    rest = [x for x in positions if x > current]
    if rest:
        return rest[0]
    return positions[0]
    

pattern = "roygbv"

program = input().strip()


distance = 0
cur = 0
for x in program:
    p = pattern.index(x)

    if p > cur:
        distance += p - cur
    else:
        distance += p + 6 - cur
    cur = p
print(distance)
        
        
        
