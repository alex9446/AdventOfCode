from statistics import mean, median

INPUT = list(map(int, open('input.txt').read().split(',')))
median_pos = round(mean(INPUT)+1)

print(median_pos)

print(sum(map(lambda x:sum(range(int(abs(x-median_pos))+1)), INPUT)))
