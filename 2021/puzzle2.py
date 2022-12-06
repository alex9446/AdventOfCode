lines=[]

with open('input1.txt') as f:
    lines=[int(line) for line in f.read().split()]

groups=[lines[num]+lines[num-1]+lines[num-2] for num in range(0, len(lines)) if num>1]

prev=groups[0]
increased=0

for group in groups:
    increased += 1 if group > prev else 0
    prev = group

print(increased)
