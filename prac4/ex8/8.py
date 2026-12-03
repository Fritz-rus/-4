months = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

with open("input.txt", "r", encoding="utf-8") as inp:
    text = inp.readlines()

with open("output.txt", "w", encoding="utf-8") as out:
    start = 0

    for days in months:
        month = text[start:start + days]

        total = 0
        for i in month:
            total += int(i)

        average = total / days

        out.write(str(average) + "\n")

        start += days