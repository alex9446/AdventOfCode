from icecream import ic

lines = [line for line in open('input.txt').read().split('\n') if line]

group=0
coord_num={}
groups_num={}
adiacent_symb=set()

for nline in range(len(lines)):
    for nchar in range(len(lines[nline])):
        char = lines[nline][nchar]
        if char.isdigit():
            # ic(char)
            coord_num[f'{nline}:{nchar}']=group
            groups_num[group]=char if group not in groups_num else groups_num[group]+char
        else:
            if char != '.':
                nas ={f'{nline-1}:{nchar-1}',f'{nline-1}:{nchar}',f'{nline-1}:{nchar+1}',
                      f'{nline}:{nchar-1}',f'{nline}:{nchar+1}',
                      f'{nline+1}:{nchar-1}',f'{nline+1}:{nchar}',f'{nline+1}:{nchar+1}'}
                adiacent_symb.update(nas)
                # ic(nas)
            group+=1 #newgroup
    group+=1 #newgroup

ic(coord_num)
groups_num = {k:int(v) for k,v in groups_num.items()}
ic(groups_num)
# ic(adiacent_symb)

filtered_coord_num = {k:v for k,v in coord_num.items() if k in adiacent_symb}
filtered_groups_num = {k:int(v) for k,v in groups_num.items() if k in filtered_coord_num.values()}
ic(filtered_groups_num)
ic(sum(filtered_groups_num.values()))
