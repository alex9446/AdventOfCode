lines = []

with open('input3.txt') as f:
    lines = f.read().split('\n')

a,b,c,d,e,f,g,h,i,l,m,n=[],[],[],[],[],[],[],[],[],[],[],[]

for line in lines:
    if not line:
        break
    a.append(line[0])
    b.append(line[1])
    c.append(line[2])
    d.append(line[3])
    e.append(line[4])
    f.append(line[5])
    g.append(line[6])
    h.append(line[7])
    i.append(line[8])
    l.append(line[9])
    m.append(line[10])
    n.append(line[11])

max_a = max(set(a), key=a.count)
max_b = max(set(b), key=b.count)
max_c = max(set(c), key=c.count)
max_d = max(set(d), key=d.count)
max_e = max(set(e), key=e.count)
max_f = max(set(f), key=f.count)
max_g = max(set(g), key=g.count)
max_h = max(set(h), key=h.count)
max_i = max(set(i), key=i.count)
max_l = max(set(l), key=l.count)
max_m = max(set(m), key=m.count)
max_n = max(set(n), key=n.count)

goodbin = ''.join([max_a,max_b,max_c,max_d,max_e,max_f,max_g,max_h,max_i, max_l,max_m,max_n])
revbin = ''.join(list(map(lambda x:'0' if x=='1' else '1', goodbin)))

d_good=int(goodbin, 2)
d_rev=int(revbin, 2)

print(d_good)
print(d_rev)
print(d_good*d_rev)
