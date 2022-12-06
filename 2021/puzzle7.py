from itertools import chain

SORTED = [0,56,39,4,52,7,73,57,65,13,3,72,69,96,18,9,49,83,24,31,12,64,29,21,80,71,66,95,2,62,68,46,11,33,74,88,17,15,5,6,98,30,51,78,76,75,28,53,87,48,20,22,55,86,82,90,47,19,25,1,27,60,94,38,97,58,70,10,43,40,89,26,34,32,23,45,50,91,61,44,35,85,63,16,99,92,8,36,81,84,79,37,93,67,59,54,41,77,42,14]

file = ''

with open('input4.txt') as f:
    file = f.read()

tables = file.split('\n\n')

def vertical(lists, scan):
    for list in lists:
        yield list[scan]

def row_col(table:str):
    lines_raw = [line.replace('  ', ' ').split(' ') for line in table.split('\n') if line]
    lines_num = [[int(num) for num in line if num] for line in lines_raw]
    table_sum = sum([sum(line) for line in lines_num])
    lines_col = [list(vertical(lines_num, n)) for n in range(0, len(lines_num[0]))]
    table_in_line = list(chain(*lines_num))
    return {
        'sum': table_sum,
        'row': lines_num,
        'col': lines_col,
        'til': table_in_line
    }

tables_dict = list(map(row_col, tables))
print(tables_dict)
print('compute')
print(f'tables: {len(tables_dict)}')

for n in range(1, len(SORTED)):
    popped_num = SORTED[:n]
    for table in tables_dict:
        row = table['row']
        col = table['col']
        til = table['til']
        any_row = any([all(map(lambda x:x in popped_num, row_line)) for row_line in row])
        any_col = any([all(map(lambda x:x in popped_num, col_line)) for col_line in col])
        if any_row or any_col:
            last_sorted = popped_num[-1]
            unmarked = list(filter(lambda x:x not in popped_num, til))
            sum_unmarked = sum(unmarked)
            print(sum_unmarked)
            print(last_sorted)
            print(f'Total: {sum_unmarked*last_sorted}')
            print(f'turn: {len(popped_num)}')
            tables_dict.remove(table)
            # exit()
