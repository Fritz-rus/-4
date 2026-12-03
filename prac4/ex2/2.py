with open("input.txt", "r", encoding="utf-8") as inp:
    text = []
    for i in inp:
        if i[0].lower() == 'a':
            text.append(i)

with open("output.txt", "w", encoding="utf-8") as out:
    for i in text:
        out.write(i)