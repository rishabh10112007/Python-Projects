# SIMPLE INTEREST CALCULATOR
while True:
    try:
        principal = float(input("Enter the principal amount: "))
        rate = float(input("Enter the rate of interest: "))
        time = float(input("Enter the time period: "))
        interest = (principal * rate * time) / 100
        print("The simple interest is: ", interest)
        total_amount = principal + interest
        print("The total amount after interest is: ", total_amount)
        print("Do you want to calculate again? (yes/no)")
        choice = input().lower()
        if choice == "no":
                        print("Thank you for using the Simple Interest Calculator.")
                        break
        elif choice != "yes":
            print("Please enter yes or no")
    except ValueError:
        print("Invalid input. Please enter numeric values.")