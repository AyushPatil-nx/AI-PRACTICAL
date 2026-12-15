rooms = {'A': 'Dirty', 'B': 'Dirty'}
loc = 'A'
table = {
    ('A', 'Dirty'): 'SUCK', ('A', 'Clean'): 'RIGHT',
    ('B', 'Dirty'): 'SUCK', ('B', 'Clean'): 'LEFT'
}

while True:
    if all(v == 'Clean' for v in rooms.values()):
        print('Both rooms clean. STOP')
        break
    action = table[(loc, rooms[loc])]
    print(loc, '->', action)
    if action == 'SUCK':
        rooms[loc] = 'Clean'
    elif action == 'RIGHT':
        loc = 'B'
    else:
        loc = 'A'
