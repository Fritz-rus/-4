s = ''
try:
    with open("input.txt", "r", encoding="utf-8") as inp:
        N = int(inp.readline())
        text = []
        for i in inp:
            text.append(i)
        if len(text) == N:
            s = "YES"
        else:
            s = "NO"
except ValueError:
    s = "ERROR"

with open("output.txt", "w", encoding="utf-8") as out:
    out.write(s)
