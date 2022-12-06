lines=[]

with open('input1.txt') as f:
    lines=[int(line) for line in f.read().split()]

prev=lines[0]
increased=0

for line in lines:
    increased += 1 if line > prev else 0
    prev = line

print(increased)
