lines = []

with open('input2.txt') as f:
    lines = f.read().split('\n')

hor = 0
dep = 0

for line in lines:
    if not line:
        break
    dir, rnum = line.split(' ')
    num = int(rnum)
    if dir == 'forward':
        hor += num
    elif dir == 'down':
        dep += num
    else:
        dep -= num

print(f'Hor: {hor}')
print(f'Dep: {dep}')
print(f'Tot: {hor*dep}')
