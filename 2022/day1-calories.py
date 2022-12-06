# FILE = open('input.txt').read()

# elves_cal=FILE.split('\n\n')

# elves_sum=map(lambda x:sum(map(int, x.strip().split('\n'))), elves_cal)

# print(sum(sorted(elves_sum)[-3:]))


print(sum(sorted(map(lambda x:sum(map(int, x.strip().split('\n'))), open('input.txt').read().split('\n\n')))[-3:]))
