signal = open('input.txt').read()

for i in range(len(signal)):
    part_sign = signal[i-14:i]
    if part_sign:
        if len(set(part_sign)) > 13:
            print(part_sign)
            print(i)
            break
