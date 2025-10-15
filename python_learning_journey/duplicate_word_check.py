import re

def duplicate_word_check(sentence):
    words = re.findall(r'\b\w+\b', sentence)
    seen = set()
    for word in words:
        if word in seen:
            return True
        seen.add(word)
    return False

def run():
    user_input = input("Enter a sentence: ")
    if duplicate_word_check(user_input):
        print("Duplicate words found.")
    else:
        print("No duplicate word found.")
