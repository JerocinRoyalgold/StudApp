students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    student = {
        "name": name,
        "roll_no": roll_no
    }

    students.append(student)
    print("Student added successfully!")

def view_students():
    print("\n--- Student List ---")

    if not students:
        print("No students found.")
        return

    for student in students:
        print("Name:", student["name"])
        print("Roll No:", student["roll_no"])
        print("------------------")

# NEW FEATURE: Search Student
def search_student():
    search_roll = input("Enter roll number to search: ")

    found = False

    for student in students:
        if student["roll_no"] == search_roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Roll No:", student["roll_no"])
            found = True
            break

    if not found:
        print("Student not found!")

while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("Application closed.")
        break
    else:
        print("Invalid choice!")