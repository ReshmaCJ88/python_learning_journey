def run():
    word = input("Enter a word: ")
    char_count = {char: word.count(char) for char in word}
    print(char_count)