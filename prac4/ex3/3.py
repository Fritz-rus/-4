with open("input.txt", "r", encoding="utf-8") as inp:
    text = []
    for i in inp:
        text.append(i[0])

with open("output.txt", "w", encoding="utf-8") as out:
    for i in text:
        out.write(i)