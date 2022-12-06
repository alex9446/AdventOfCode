lines = []

with open('input2.txt') as f:
    lines = f.read().split('\n')

hor = 0
aim = 0
dep = 0

for line in lines:
    if not line:
        break
    dir, rnum = line.split(' ')
    num = int(rnum)
    if dir == 'forward':
        hor += num
        dep += aim * num
    elif dir == 'down':
        aim += num
    else:
        aim -= num

print(f'Hor: {hor}')
print(f'Aim: {aim}')
print(f'Dep: {dep}')
print(f'Tot: {hor*dep}')
