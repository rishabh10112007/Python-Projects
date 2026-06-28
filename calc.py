# Calculator
while True:
    operation = input("Enter operation (+, -, *, /, %, exit): ")
    if operation == "exit":
        print("Exiting the calculator. Goodbye!")
        break
    try:
        num1 =float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers.")
        continue
    if operation == "+":
        print(num1 + num2)
    elif operation == "-":
        print(num1 - num2)
    elif operation == "*":
        print(num1 * num2)
    elif operation == "/"or operation == "%":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        elif operation == "/":
            print(num1 / num2)
        else:
            print(num1 % num2)
    else:
        print("Invalid operation. Please try again.")
    print()  # Print a blank line for better readability
