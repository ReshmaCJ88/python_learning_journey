def word_counter(text):
    text = text.lower()

    for ch in ",.!?;:":
        text = text.replace(ch, "")

    words = text.split()
    word_count = {word: words.count(word) for word in set(words)}
    return word_count

def run():
    sentence = input("Enter a sentence or paragraph: ")
    counts = word_counter(sentence)

    print("\nWord Frequency:")
    for word, count in counts.items():
        print(f"{word}: {count}")