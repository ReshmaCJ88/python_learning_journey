from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        key = ''.join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    filtered_groups = [group for group in groups.values() if len(group) > 1]
    return filtered_groups

def run():
    input_words = input("Enter words separated by space: ")
    words = input_words.lower().split()
    anagram_groups = group_anagrams(words)
    print(list(anagram_groups))
