
# Task 3: Word Analysis using Functions and Dictionary

def word_analysis(sentence):

    words = sentence.split()

    total_words = len(words)

    longest_word = max(words, key=len)

    frequency = {}

    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1

    print("Total Words:", total_words)
    print("Longest Word:", longest_word)

    print("\nWord Frequency:")

    for word, count in frequency.items():
        print(word, ":", count)


sentence = input("Enter a sentence: ")

word_analysis(sentence)
