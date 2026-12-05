def press(value, button):
    if button == 'bksp':
        return int(str(value)[:-1]) if len(str(value)) > 1 else 0
    if button == 'oct':
        return int(oct(value)[2:])
    if button.startswith('/'):
        return value // int(button[1:])
    if button.startswith('*'):
        return value * int(button[1])
    parts = button.split('->')
    if len(parts) > 1:
        return int(str(value).replace(parts[0], parts[1]))
    return int(str(value) + button)


buttons = [x[1:-1] for x in input().split()]
reached = {0}
current = {0}
depth = 3
while depth:
   new_values = [press(c, b) for b in buttons for c in current]
   new_values = [v for v in new_values if v not in reached]
   reached.update(new_values)
   current = new_values
   depth -= 1
print(sum(reached))
