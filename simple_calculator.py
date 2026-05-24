print("Simple Calculator")

def add(n, m):
    return n + m

def subtract(n, m):
    return n - m

def multiply(n, m):
    return n * m

def divide(n, m):
    return n / m


while True:
    first_num = int(input("Enter first number: "))
    second_num = int(input("Enter second number: "))
    operation = input("Enter operation (+, -, *, /): ")

    if operation == "+":
        result = add(first_num, second_num)
        print(f"Result: {result}")

    elif operation == "-":
        result = subtract(first_num, second_num)
        print(f"Result: {result}")

    elif operation == "*":
        result = multiply(first_num, second_num)
        print(f"Result: {result}")

    elif operation == "/":
        if second_num == 0:
            print("You cannot divide by zero.")
        else:
            result = divide(first_num, second_num)
            print(f"Result: {result}")

    else:
        print("Invalid operation")

    again = input("Do you want to continue? (yes/no): ")
    if again.lower() != "yes":
        break