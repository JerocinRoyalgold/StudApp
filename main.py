students = []

def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    subjects = ["Physics", "Chemistry", "Maths", "Tamil", "English"]

    marks = {}

    for subject in subjects:
        mark = float(input(f"Enter {subject} mark: "))
        marks[subject] = mark

    total = sum(marks.values())
    average = total / 5

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    elif average >= 40:
        grade = "E"
    else:
        grade = "F"

    student = {
        "name": name,
        "roll_no": roll_no,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": grade
    }

    students.append(student)
    print("Student added successfully!")

def display_student(student):

    print("\nStudent Details")
    print("----------------------")

    print("Name:", student["name"])
    print("Roll No:", student["roll_no"])

    print("\nSubject Marks:")

    for subject, mark in student["marks"].items():
        print(subject, ":", mark)

    print("----------------------")
    print("Total Marks:", student["total"])
    print("Average:", round(student["average"], 2))
    print("Grade:", student["grade"])

def view_students():
    print("\n--- Student List ---")

    if not students:
        print("No students found.")
        return

    for student in students:
        display_student(student)

# NEW FEATURE: Search Student
def search_student():
    search_roll = input("Enter roll number to search: ")

    found = False

    for student in students:
        if student["roll_no"] == search_roll:
            print("\nStudent Found!")
            display_student(student)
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