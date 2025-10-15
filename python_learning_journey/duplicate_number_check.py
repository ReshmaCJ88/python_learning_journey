def contains_duplicates(num_list):
    seen = set()
    for num in num_list:
        if num in seen:
            return True
        seen.add(num)
    return False

def run():
    user_input = input("Enter the numbers separated by a space: ")
    try:
        num_list = list(map(int, user_input.split()))
    except ValueError:
        print("Invalid input. Exiting...")
        return

    if contains_duplicates(num_list):
        print("Duplicate numbers found.")
    else:
        print("No duplicate numbers found.")