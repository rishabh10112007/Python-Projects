#STUDENT RECORD MANAGEMENT SYSTEM_DICTIONARY
import json
try:
    with open("students.json", "r") as file:
        student_records = json.load(file)

except FileNotFoundError:
    student_records = {}
def save_data():
    with open("students.json", "w") as file:
        json.dump(student_records, file, indent=4)
print("Welcome to the Student Record Management System")
while True:
    print("1. Add Student Record")
    print("2. View Student Records")
    print("3. Update Student Record")
    print("4. Delete Student Record")
    print("5. Search Student Record")
    print("6. Exit")
    print("Please select an option (1-6):")
    try:
        choice = int(input("enter your choice: "))
    except ValueError:
        print("Enter numbers only")
        continue
    if choice==1:
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        try:
            age = int(input("Enter Student Age: "))
            marks = float(input("Enter Student Marks: "))
        except ValueError:
            print("Age and marks must be numbers")
            continue
        if student_id in student_records:
            print("Student already exists")
        else:
            student_records[student_id] = {"name": name,"age": age,"marks": marks}
            save_data()
            print("Student record added successfully.")
    elif choice==2:
        if not student_records:
            print("No student records found.")
        else:
            for student_id, details in student_records.items():
                print(f"Student ID: {student_id}, Name: {details['name']}, Age: {details['age']}, Marks: {details['marks']}")
    elif choice==3:
        student_id = input("Enter Student ID to update: ")
        if student_id in student_records:
            name = input("Enter new Student Name: ")
            age = int(input("Enter new Student Age: "))
            marks = float(input("Enter new Student Marks: "))
            student_records[student_id] = {"name": name, "age": age, "marks": marks}
            save_data()
            print("Student record updated successfully.")
        else:
            print("Student ID not found.")
    elif choice==4:
        student_id = input("Enter Student ID to delete: ")
        if student_id in student_records:
            del student_records[student_id]
            save_data()
            print("Student record deleted successfully.")
        else:
            print("Student ID not found.")
    elif choice==5:
        student_id=input("Enter Student ID to search: ")
        if student_id in student_records:
            details=student_records[student_id]
            print(f"Student ID: {student_id}, Name: {details['name']}, Age: {details['age']}, Marks: {details['marks']}")
        else:
            print("Student ID and record not found.")
    elif choice==6:
        print("Exiting the Student Record Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid option (1-6).")
