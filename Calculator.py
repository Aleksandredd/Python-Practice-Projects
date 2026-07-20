
while True:
    print("\n===== Calculator =====")

    first = input("Enter first number (or type 'exit' to quit): ")

    if first.lower().strip() == "exit":
        print("Calculator closed.")
        break

    try:
        num1 = float(first)
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Please enter valid numbers!")
        continue

    operation = input("Choose operation (+, -, *, /): ")

    if operation == "+":
        print("Result:", num1 + num2)

    elif operation == "-":
        print("Result:", num1 - num2)

    elif operation == "*":
        print("Result:", num1 * num2)

    elif operation == "/":
        if num2 == 0:
            print("Error! Division by zero is not allowed.")
        else:
            print("Result:", num1 / num2)

    else:
        print("Invalid operation!")