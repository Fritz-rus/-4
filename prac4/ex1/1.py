with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()

text = text.upper()

with open("output.txt", "w", encoding="utf-8") as file:
    file.write(text)