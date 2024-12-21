lines = open('input.txt').read().split('\n')

left = []
right = []
for line in lines:
    l_raw, r_raw = line.split('   ')
    left.append(int(l_raw))
    right.append(int(r_raw))


def p1():
    left_s = sorted(left)
    right_s = sorted(right)
    diff = []
    for i in range(len(left)):
        diff.append(abs(left_s[i]-right_s[i]))
    print(sum(diff))


def p2():
    sim = []
    for ll in left:
        sim.append(ll*right.count(ll))
    print(sum(sim))


p2()
