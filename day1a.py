with open('day1.txt') as f:
    lines = [line.rstrip() for line in f]

checked = {}
for line in lines:
    line = int(line)
    if line not in checked:
        checked[line] = 1
    else:
        checked[line] += 1

asc = {k: v for k, v in sorted(checked.items(), key=lambda item: item[1])}

print(list(asc.keys())[-1] * list(asc.keys())[-2] * list(asc.keys())[-3])