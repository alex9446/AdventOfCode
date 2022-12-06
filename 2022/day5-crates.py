crates, moves = open('input.txt').read().split('\n\n')
ind_crates={}

for line in crates.split('\n')[:-1]:
    ll=list(line)
    for pos in range(9):
        if ll[4*pos+1] != ' ':
            try:
                ind_crates[pos+1].append(ll[4*pos+1])
            except KeyError:
                ind_crates[pos+1] = []
                ind_crates[pos+1].append(ll[4*pos+1])

ind_crates = {k:list(reversed(v)) for k,v in ind_crates.items()}

print(ind_crates)

for move in moves.split('\n'):
    ms = move.split(' ')
    if len(ms) > 5:
        many = int(ms[1])
        fr = int(ms[3])
        to = int(ms[5])
        popped = ind_crates[fr][-many:]
        ind_crates[fr] = ind_crates[fr][:-many]
        ind_crates[to].extend(popped)
    print(ind_crates)


# print(sorted(ind_crates.items()))

for k,v in sorted(ind_crates.items()):
    print(v[-1], end='')
print()
