import string

ALPHA = {y:x for x,y in enumerate(string.ascii_letters, start=1)}

bags = [l.strip() for l in open('input.txt').readlines()]

groups_common = [set.intersection(*[set(s) for s in bags[i:i+3]]) for i in range(0, len(bags), 3)]

groups_priority = [ALPHA[list(letter)[0]] for letter in groups_common]

# total_priority = 0
# for bag in bags:
#     bag_len = len(bag)//2
#     inter = set(bag[:bag_len]) & set(bag[bag_len:])
#     # print(bag)
#     # print(inter)
#     total_priority += ALPHA[list(inter)[0]]

# print(total_priority)
print(sum(groups_priority))
