# 4. Text Analysis

text = "Python is simple and powerful because python is widely used"

words = text.lower().split()

word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1

print(word_count)
