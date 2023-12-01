from icecream import ic
import re, json

DIGITS = {
    'one':'1',
    'two':'2',
    'three':'3',
    'four':'4',
    'five':'5',
    'six':'6',
    'seven':'7',
    'eight':'8',
    'nine':'9'
}

document = [line for line in open('input.txt').read().split('\n') if line]

line_fld = []

for line in document:
    fd=''
    ld=''
    for n in range(len(line)):
        short_line = line[n:]
        if short_line[0].isdigit():
            fd = short_line[0] if not fd else fd
            ld = short_line[0]
        else:
            for digit in DIGITS:
                if short_line.startswith(digit):
                    conv = DIGITS[digit]
                    fd = conv if not fd else fd
                    ld = conv
    line_fld.append(fd+ld)

ic(line_fld)
ic(sum(map(int, line_fld)))
