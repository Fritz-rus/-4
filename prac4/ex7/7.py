with open("input.txt", "r", encoding="utf-8") as inp:
    text = inp.readlines()

with open("input.txt", "w", encoding="utf-8") as inp:
    for i in text:
        if i[0:-1] != '100':
            inp.write(i)