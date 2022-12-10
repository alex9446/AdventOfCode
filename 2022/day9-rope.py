moves = [line for line in open('input.txt').read().split('\n') if line]

H = {'x':1,'y':1}
T = {'x':1,'y':1}

tail_moves = [dict(T)]

def need_move():
    if abs(H['x']-T['x'])>1 or abs(H['y']-T['y'])>1:
        return True
    return False

for move in moves:
    point, many = move.split(' ')
    many = int(many)
    if point == 'R':
        H['x'] = H['x']+many
    elif point == 'L':
        H['x'] = H['x']-many
    elif point == 'U':
        H['y'] = H['y']+many
    elif point == 'D':
        H['y'] = H['y']-many
    if need_move():
        step = 1 if point in ['R','U'] else -1
        if point in ['R','L']:
            T['y'] = H['y']
            for i in range(T['x']+step, H['x'], step):
                T['x'] = i
                tail_moves.append(dict(T))
        else:
            T['x'] = H['x']
            for i in range(T['y']+step, H['y'], step):
                T['y'] = i
                tail_moves.append(dict(T))

print(len([dict(t) for t in {tuple(d.items()) for d in tail_moves}]))
