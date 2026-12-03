n = 0

try:
    with open("input.txt", "r", encoding="utf-8") as inp:
        p1 = int(inp.readline())
        p2 = int(inp.readline())
        p3 = int(inp.readline())

    n = p1 / p2 + p3

except ValueError:
    n = "data error"

except ZeroDivisionError:
    n = "division by 0"

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(str(n))
