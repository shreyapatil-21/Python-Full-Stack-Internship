def count_words(sentence):
    words = sentence.lower().split()
    frequency = {}

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    return frequency


sentence = input("Enter a sentence: ")

result = count_words(sentence)

print("Word Frequency:")
for word, count in result.items():
    print(word, ":", count)
