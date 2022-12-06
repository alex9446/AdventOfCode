INPUT = list(line.strip().split(' | ')[1] for line in open('input.txt').readlines())

flat_list = [item for sublist in INPUT for item in sublist.split(' ')]

count = {}
for word in flat_list:
    try:
        count[len(word)] += 1
    except KeyError:
        count[len(word)] = 1

print(count)

single_key = dict((key, value) for (key, value) in count.items() if key in [2,3,4,7])

print(single_key)

print(sum(single_key.values()))
