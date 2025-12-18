

from database import create_table, add_student, view_students

create_table()

while True:
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        course = input("Enter course: ")
        email = input("Enter email: ")
        add_student(name, age, course, email)
        print("Student added successfully")

    elif choice == "2":
        students = view_students()
        if len(students) == 0:
            print("No students found")
        else:
            for s in students:
                print(f"ID: {s[0]}, Name: {s[1]}, Age: {s[2]}, Course: {s[3]}, Email: {s[4]}")

    elif choice == "3":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.")
