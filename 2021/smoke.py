INPUT = [[int(y) for y in x.strip()] for x in open('input.txt').readlines()]

# print(INPUT)

lower_point = []

line_len = len(INPUT[0])
for line in range(len(INPUT)):
    for coord in range(line_len):
        nord=INPUT[line-1][coord] if line > 0 else 9
        sud=INPUT[line+1][coord] if line < len(INPUT)-1 else 9
        est=INPUT[line][coord+1] if coord < line_len-1 else 9
        west=INPUT[line][coord-1] if coord > 0 else 9
        point = INPUT[line][coord]
        min_around = min(nord,sud,est,west)
        if point < min_around:
            lower_point.append(point+1)

print(sum(lower_point))
