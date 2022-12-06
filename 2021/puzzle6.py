lines = []

with open('input3.txt') as f:
    lines = f.read().split('\n')

def vli(lists,scan):
    for list in lists:
        yield list[scan]

scan=0
min_list = [line for line in lines if line!='']

while len(min_list)>1:
    vert_list = list(vli(min_list, scan))
    zero_occ = vert_list.count('0')
    one_occ = vert_list.count('1')
    win = '1' if zero_occ > one_occ else '0'
    min_list = list(filter(lambda x:x[scan]==win, min_list))
    scan += 1

print(min_list)
print(int(min_list[0], 2))
