#Notes
print("This program will write data to a file named 'file.txt'.")
while True:
    print("1. Add note")
    print("2. View notes")
    print("3. Delete all notes")
    print("4. Exit")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if choice == 1:
        a = input("Enter data to write to file: ")
        if a.strip() == "":
            print("Note cannot be empty")
            continue
        with open("file.txt", "a") as f:
            f.write(a+"\n")
    elif choice == 2:
        try:
            with open("file.txt", "r") as f:
                print(f.read())
        except FileNotFoundError:
            print("No notes found.")
    elif choice == 3:
        with open("file.txt", "w") as f:
            f.write("")
        print("All notes deleted.")
    elif choice == 4:
        print("Exiting program.")
        break
    else:
        print("Invalid choice.")