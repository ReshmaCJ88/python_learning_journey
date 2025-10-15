def filter_evens(numbers):
    evens = [num for num in numbers if num % 2 == 0]
    return evens

def run():
    user_input = input("Enter the numbers separated by a space: ")
    try:
        numbers = list(map(int, user_input.split()))
    except ValueError:
        print("Invalid input!! Exiting program.")
        return

    evens = filter_evens(numbers)
    for even in evens:
        print(even)
