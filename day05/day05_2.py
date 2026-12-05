def _press(value, button):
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

def press(value, button):
    newvalue = _press(value, button)
    return newvalue if newvalue < 10000 else value

buttons = [x[1:-1] for x in input().split()]
reached = {0}
current = {0}
while True:
   new_values = [press(c, b) for b in buttons for c in current]
   new_values = [v for v in new_values if v not in reached]
   if len(new_values) == 0:
       break
   reached.update(new_values)
   current = new_values
print(sum(reached))
