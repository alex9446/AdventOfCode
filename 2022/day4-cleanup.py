pairs = [l.strip() for l in open('input.txt').readlines()]

overpair=0
for pair in pairs:
    a, b = pair.split(',')
    a1, a2 = map(int, a.split('-'))
    b1, b2 = map(int, b.split('-'))
    ar, br = set(range(a1,a2+1)), set(range(b1,b2+1))
    # print(ar,br)
    overpair += 1 if ar & br else 0

print(overpair)
