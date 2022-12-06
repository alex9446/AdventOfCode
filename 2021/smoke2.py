INPUT = [[int(y) for y in x.strip()] for x in open('input.txt').readlines()]

good_points={}

def string_coord(y,x):
    return f'{y},{x}'

line_len = len(INPUT[0])
for line in range(len(INPUT)):
    for coord in range(line_len):
        if INPUT[line][coord] != 9:
            sopra = INPUT[line-1][coord] if line > 0 else 9
            sinistra = INPUT[line][coord-1] if coord > 0 else 9
            destra = INPUT[line][coord+1] if coord < line_len-1 else 9
            if sopra != 9:
                good_points[string_coord(line,coord)]=good_points[string_coord(line-1,coord)]
                continue
            if sinistra != 9:
                good_points[string_coord(line,coord)]=good_points[string_coord(line,coord-1)]
                continue
            good_points[string_coord(line,coord)]=string_coord(line,coord)

good_groups={}
for k,v in good_points.items():
    try:
        good_groups[v].append(k)
    except KeyError:
        good_groups[v] = [k]

print(good_groups)
