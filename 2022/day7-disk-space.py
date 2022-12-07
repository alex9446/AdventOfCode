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
                folder = line_split[2]
                if folder not in system_tree:
                    system_tree[folder] = []
                    system_tree[current_dir[-1]].append(folder)
                current_dir.append(folder)
    else:
        try:
            filesize = int(line_split[0])
            system_tree[current_dir[-1]].append(filesize)
        except ValueError:
            pass

print(system_tree)
