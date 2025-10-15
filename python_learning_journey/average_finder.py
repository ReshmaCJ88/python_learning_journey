def find_average(array):
    if len(array) == 0:
        return 0
    average = sum(array) / len(array)
    return average

def run():
    user_input = input("Enter the numbers separated by a space: ")

    try:
        numbers = list(map(int, user_input.split()))
    except ValueError:
        print("Error: Please enter only numbers separated by spaces.")
        return

    if not numbers:
        print("No numbers were entered.")
        return

    average = find_average(numbers)
    print(f"Average: {average}")