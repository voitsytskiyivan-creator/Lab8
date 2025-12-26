with open("input.txt", "r", encoding="utf-8") as src:
    text = src.read()
with open("output.txt", "w", encoding="utf-8") as dst:
    dst.write(text)