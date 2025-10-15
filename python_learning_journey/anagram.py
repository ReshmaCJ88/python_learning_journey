def is_anagram(word1, word2):
    s1_clean = word1.replace(" ", "").lower()
    s2_clean = word2.replace(" ", "").lower()
    return sorted(s1_clean) == sorted(s2_clean)

def run():
    word1 = input("Enter first word: ")
    word2 = input("Enter second word: ")
    anagram = is_anagram(word1, word2)
    if anagram:
        print(f"{word1} and {word2} are anagrams")
    else:
        print(f"{word1} and {word2} are not anagrams")