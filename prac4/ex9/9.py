with open("input.txt", "r", encoding="utf-8") as f:
    t = f.readlines()
    text = []
    for i in range(1, len(t), 2):
        text.append(t[i])

with open("output.txt", "w", encoding="utf-8") as o:
    for i in text:
        o.write(i)
