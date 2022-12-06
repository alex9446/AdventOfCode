import json
from itertools import chain
from collections import Counter

lines = []

with open('input5.txt') as f:
    lines = [line for line in f.read().split('\n') if line]

def read_coordinates(coord:str):
    a,b = coord.split(' -> ')
    ax,ay = a.split(',')
    bx,by = b.split(',')
    type = 'vhline' if (ax==bx or ay==by) else 'line'
    type = 'point' if (ax==bx and ay==by) else type
    return {
        'type': type,
        'a': {
            'x': int(ax),
            'y': int(ay)
        },
        'b': {
            'x': int(bx),
            'y': int(by)
        }
    }

def calc_points_vh(coord:dict) -> list:
    ax,ay=coord['a']['x'],coord['a']['y']
    bx,by=coord['b']['x'],coord['b']['y']
    if ax==bx and ay<by:
        return [f'{ax}@{y}' for y in range(ay, by+1)]
    if ax==bx and ay>by:
        return [f'{ax}@{y}' for y in range(by, ay+1)]
    elif ay==by and ax<bx:
        return [f'{x}@{ay}' for x in range(ax, bx+1)]
    elif ay==by and ax>bx:
        return [f'{x}@{ay}' for x in range(bx, ax+1)]
    return None

def calc_points_dl(coord:dict) -> list:
    ax,ay=coord['a']['x'],coord['a']['y']
    bx,by=coord['b']['x'],coord['b']['y']
    if ax<bx and ay<by:
        tras=bx-ax
        return [f'{ax+t}@{ay+t}' for t in range(0, tras+1)]
    elif ax>bx and ay<by:
        tras=ax-bx
        return [f'{ax-t}@{ay+t}' for t in range(0, tras+1)]
    elif ax>bx and ay>by:
        tras=ax-bx
        return [f'{ax-t}@{ay-t}' for t in range(0, tras+1)]
    elif ax<bx and ay>by:
        tras=bx-ax
        return [f'{ax+t}@{ay-t}' for t in range(0, tras+1)]
    return None


lop = []

pal = list(map(read_coordinates, lines))

points = list(filter(lambda i:i['type']=='point', pal))
vhline = list(filter(lambda i:i['type']=='vhline', pal))
line = list(filter(lambda i:i['type']=='line', pal))

lop += list(chain(*list(map(calc_points_vh, vhline))))
# lop += list(chain(*list(map(calc_points_dl, line))))

pointCount = dict(Counter(lop))
plus2 = {c:n for c,n in pointCount.items() if n>=2}

print(json.dumps(plus2, sort_keys=True, indent=4))
print(len(plus2))
