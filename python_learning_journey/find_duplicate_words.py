import re
from collections import Counter


def find_duplicate_words(sentence):
    words = re.findall(r'\b\w+\b', sentence)
    word_count = Counter(words)

    duplicate_words = [word for word, count in word_count.items() if count > 1]
    return duplicate_words

def run():
    sentence = input('Enter a sentence: ')
    duplicate_words = find_duplicate_words(sentence)
    print(duplicate_words)