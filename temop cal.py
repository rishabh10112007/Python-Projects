#Temperature conversion program
while True:
    try:
        n=int(input("Enter 1 for Celsius to Fahrenheit or 2 for Fahrenheit to Celsius or 3 to exit: "))
    except ValueError:
        print("Invalid input. Please enter a numeric value.")
        continue
    if n==3:
        print("Exiting the program.")
        break
    if n==1:
        try:
            temp = float(input("Enter temperature in Celsius: "))
            print("Temperature in Fahrenheit is: ", (temp * 9/5) + 32)
            print()
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
    elif n==2:
        try:
            temp = float(input("Enter temperature in Fahrenheit: "))
            print("Temperature in Celsius is: ", (temp - 32) * 5/9)
            print()
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
    else:
        print("Invalid input")