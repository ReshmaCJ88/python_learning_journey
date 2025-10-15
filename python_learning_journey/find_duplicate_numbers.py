from collections import Counter


def find_duplicate_numbers(numbers):
    counter = Counter(numbers)
    duplicate_numbers = [num for num, count in counter.items() if count > 1]
    return duplicate_numbers

def run():
    global nums
    user_input = input("Enter the numbers separated by a space: ")
    try:
        nums = list(map(int, user_input.split()))
    except ValueError:
        print("Invalid input. Exiting...")

    result = find_duplicate_numbers(nums)
    for num in result:
        print(num)