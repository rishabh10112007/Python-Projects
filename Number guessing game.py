#Number guessing game
import random
num=random.randint(1,100)
attempt=0
while True:
    try:
        guess=int(input("Enter integer btw 1 to 100: "))
    except ValueError:
        print("Invalid input! Please enter an integer.")
        continue
    if guess<1 or guess>100:
        print("Invalid input! Please enter an integer between 1 and 100.")
        continue
    attempt+=1
    if guess<num:
        print("too low")
        print(f"you have {7-attempt} attempts left")
    elif guess>num:
        print("too high")
        print(f"you have {7-attempt} attempts left")
    else:
        print(f"congratulations! you guessed the number {num} in {attempt} attempts")
        break
    if attempt==7:
        print(f"Sorry! you have used all attempts. The number was {num}")
        break
