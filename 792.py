with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()
words = text.split()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
freq_list = [(count, word) for word, count in word_count.items()]
freq_list.sort(key=lambda x: (-x[0], x[1]))
for count, word in freq_list:
    print(word)