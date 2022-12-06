INPUT = list(map(int, open('input.txt').read().split(',')))

rank = dict((i, INPUT.count(i)) for i in INPUT)

for i in range(1, 257):
    rank = dict((key-1, value) for (key, value) in rank.items())
    if -1 in rank:
        reproduct = rank.pop(-1)
        try:
            rank[6] += reproduct
        except KeyError:
            rank[6] = reproduct
        rank[8] = reproduct
    #print(f'Day: {i} Fish: {rank}')
    
print(sum(rank.values()))
