text = """
data science is interesting
data science uses data
python is useful
data is important
python is easy
"""

words = text.split()

frequency = {}

for word in words:

    if word in frequency:
        frequency[word] += 1

    else:
        frequency[word] = 1


print("Word Frequencies:")

for word, count in frequency.items():
    print(word, ":", count)


print("\nTop 10 Words:")

top_words = sorted(
    frequency.items(),
    key=lambda x: x[1],
    reverse=True
)

for word, count in top_words[:10]:
    print(word, ":", count)