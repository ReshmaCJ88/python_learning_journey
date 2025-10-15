def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    return "Error: Division by zero!" if b == 0 else a / b

def run():
    print("Simple Calculator")
    print("Choose operation: +, -, *, /")
    choice = input("Enter choice: ")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers.")
        return

    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide
    }

    operation = operations.get(choice)

    if operation:
        result = operation(num1, num2)
        print(f"Result: {result}")
    else:
        print("Invalid input! Please enter numbers.")
