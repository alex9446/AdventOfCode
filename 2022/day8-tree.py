lines = open('input.txt').read().split('\n')
lines = [[int(tree) for tree in line] for line in lines if line]
line_len = len(lines[0])
input_len = len(lines)

visible = 0


# for i in range(input_len):
#     for t in range(line_len):
#         if i in [0, input_len-1] or t in [0, line_len-1]:
#             # print('Visible')
#             visible += 1
#             continue
#         left = [lines[i][var_t] for var_t in range(0, t)]
#         right = [lines[i][var_t] for var_t in range(t+1, line_len)]
#         up = [lines[var_i][t] for var_i in range(0, i)]
#         down = [lines[var_i][t] for var_i in range(i+1, input_len)]
#         tree_h = lines[i][t]
#         short_around = min([max(left),max(right),max(up),max(down)])
#         if tree_h > short_around:
#             visible += 1

scenic_max = 0
for i in range(input_len):
    for t in range(line_len):
        # if i in [0, input_len-1] or t in [0, line_len-1]:
        #     continue
        tree_h = lines[i][t]
        left = []
        for var_t in range(t-1, -1, -1):
            curr_t = lines[i][var_t]
            left.append(curr_t)
            if curr_t >= tree_h:
                break
        # left = ['X'] if not left else left
        right = []
        for var_t in range(t+1, line_len):
            curr_t = lines[i][var_t]
            right.append(curr_t)
            if curr_t >= tree_h:
                break
        # right = ['X'] if not right else right
        up = []
        for var_i in range(i-1, -1, -1):
            curr_t = lines[var_i][t]
            up.append(curr_t)
            if curr_t >= tree_h:
                break
        # up = ['X'] if not up else up
        down = []
        for var_i in range(i+1, input_len):
            curr_t = lines[var_i][t]
            down.append(curr_t)
            if curr_t >= tree_h:
                break
        # down = ['X'] if not down else down
        
        # print(f'Tree: {tree_h} Coord: {i+1}@{t+1}')
        score = len(left)*len(right)*len(up)*len(down)
        scenic_max = score if score > scenic_max else scenic_max
        # print(f'Scenic: {score}')
        # print(f'Scenic: {len(left)}*{len(right)}*{len(up)}*{len(down)}')


print(scenic_max)
