
students = []


def add_student():
    print("\n--- Add New Student ---")
    name = input("Enter name: ")
    
    try:
        age = int(input("Enter age: "))
        marks = float(input("Enter marks: "))
    except ValueError:
        print("Invalid input! Age and Marks must be numbers.")
        return
        
    city = input("Enter city: ")
    
    
    new_student = {
        "name": name,
        "age": age,
        "marks": marks,
        "city": city
    }
    students.append(new_student)
    print(f"🎉 Student {name} added successfully!")


def view_students():
    if len(students) == 0:
        print("\nNo students found.")
    else:
        for student in students:
            print("\n----- Student -----")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Marks: {student['marks']}")
            print(f"City: {student['city']}")


def search_student():
    if len(students) == 0:
        print("\nNo students available to search.")
        return
        
    search_name = input("\n Enter student name to search: ")
    found = False

    for student in students:
        if student["name"].lower() == search_name.lower():
            print("\nStudent Found!")
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Marks: {student['marks']}")
            print(f"City: {student['city']}")
            found = True
            break

    if not found:
        print("Student not found.")


while True:
    print("\n==========================")
    print(" STUDENT MANAGEMENT SYSTEM ")
    print("==========================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        print("\nThank you for using Student Management System. Goodbye! ")
        break
    else:
        print(" Invalid choice! Please enter a number between 1 and 4.")
