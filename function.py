def is_even(num):
    return num % 2 == 0
num1 = int(input("Enter a number to check if it is even or odd: "))
if is_even(num1):
    print(num1, "is even.")
else:
    print(num1, "is odd.")
def calculate(p,r,t):
    return (p*r*t/100)
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the rate of interest: "))
time = float(input("Enter the time in years: "))
simple_interest = calculate(principal, rate, time)
print("The simple interest is:", simple_interest)
print("Total amount to be paid:", principal + simple_interest)
def add(a,b):
    return a+b
def multiply(a,b):
    return a*b
def divide(a,b):
    if b==0:
        return "Error: Division by zero is not allowed."
    return a/b
def subtract(a,b):
    return a-b
def power(a,b):
    return a**b
print("Welcome to the calculator!")
def calculator():
    while True:
        print("select operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Exit")
        try:
            choice=input("Enter choice(1/2/3/4/5/6):")
            if choice=='6':
                print("Exiting the calculator. Goodbye!")
                break
            num1=float(input("Enter first number:"))
            num2=float(input("Enter second number:"))
        except ValueError:
            print("Invalid input. Please enter valid numbers.")
            continue
        if choice=='1':
            print(num1,"+",num2,"=",add(num1,num2))
        elif choice=='2':
            print(num1,"-",num2,"=",subtract(num1,num2))
        elif choice=='3':
            print(num1,"*",num2,"=",multiply(num1,num2))
        elif choice=='4':
            print(num1,"/",num2,"=",divide(num1,num2))
        elif choice=='5':
            print(num1,"^",num2,"=",power(num1,num2))
        else:
            print("Invalid input. Please select a valid operation.")
        print("---------------------------------")
calculator()
print("Thank you for using the calculator!")