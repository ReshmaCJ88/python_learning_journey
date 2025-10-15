def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def run():
    print("Simple Calculator")
    print("Choose your operation: +, -, *, /")
    choice = input("Enter your choice: ")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers.")
        return

    match choice:
        case "+":
            print("Result: ", add(num1, num2))
        case "-":
            print("Result: ", subtract(num1, num2))
        case "*":
            print("Result: ", multiply(num1, num2))
        case "/":
            print("Result: ", divide(num1, num2))
        case _:
            print("Invalid operation!")