days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open("input.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

cur_day, cur_month = map(int, lines[0].split('.'))
current_days = sum(days_in_month[:cur_month - 1]) + cur_day

n = int(lines[1])
result = []

for i in range(2, 2 + n):
    cell_num, drop_date = lines[i].split()

    d_day, d_month = map(int, drop_date.split('.'))
    drop_days = sum(days_in_month[:d_month - 1]) + d_day

    if current_days - drop_days > 3:
        result.append(cell_num)

with open("output.txt", "w", encoding="utf-8") as f:
    for cell in result:
        f.write(cell + "\n")