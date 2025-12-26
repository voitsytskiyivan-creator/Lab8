data = input("Введіть текст: ")
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(data.replace(" ", "\n"))
with open("output.txt", "r", encoding="utf-8") as f:
    print(f.read())