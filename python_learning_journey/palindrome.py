def is_palindrome(word1):
    s1 = word1.lower()
    s2 = s1[::-1]
    return s1 == s2

def run():
    word1 = input("Enter word: ")
    if is_palindrome(word1):
        print("Palindrome")
    else:
        print("Not Palindrome")
