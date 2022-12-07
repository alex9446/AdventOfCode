commands = open('input.txt').read().split('\n')

current_dir = []

system_tree={}

for line in commands:
    line_split = line.split(' ')
    if line_split[0] == '$':
        if line_split[1] == 'cd':
            if line_split[2] == '/':
                current_dir = ['/']
                if '/' not in system_tree:
                    system_tree['/'] = []
            elif line_split[2] == '..':
                current_dir.pop()
            else:
                current_path = '/'.join(current_dir)
                new_path = f"{current_path}/{line_split[2]}"
                if new_path not in system_tree:
                    system_tree[new_path] = []
                # print(current_path)
                if new_path not in system_tree[current_path]:
                    system_tree[current_path].append(new_path)
                current_dir.append(line_split[2])
    else:
        try:
            filesize = int(line_split[0])
            system_tree['/'.join(current_dir)].append(filesize)
        except ValueError:
            # pass
            if len(line_split) == 1:
                continue
            current_path = '/'.join(current_dir)
            new_path = f"{current_path}/{line_split[1]}"
            if new_path not in system_tree[current_path]:
                system_tree[current_path].append(new_path)

def get_size(folder):
    size = 0
    for e in system_tree[folder]:
        try:
            size += e
        except TypeError:
            size += get_size(e)
    return size

folder_total = {k:get_size(k) for k in system_tree.keys()}
# print(sum([size for size in folder_total.values() if size]))

# print(folder_total)

min_space = 30000000-(70000000-folder_total['/'])
print(min_space)

folder_sorted = sorted(folder_total.items(), key=lambda x:x[1])
# print(folder_sorted)

for name, size in folder_sorted:
    if size>min_space:
        print(name,size)
        break
