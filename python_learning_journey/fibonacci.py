def fibonacci_numbers():
    a, b = 1, 1
    while True:
        yield a
        a, b = b, a+b

def run(limit):
    for i, n in enumerate(fibonacci_numbers()):
        print(n)
        if i == limit - 1:
            break
'''          
def run(limit):
    for i, n in enumerate(fibonacci_numbers(), start=1):
        print(n)
        if i == limit:
            break
'''