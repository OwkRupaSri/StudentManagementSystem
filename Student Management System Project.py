students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks = input("Enter marks: ")
    
    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }
    
    students.append(student)
    print("Student added successfully!\n")


def view_students():
    if not students:
        print("No records found.\n")
        return
    
    for s in students:
        print(f"Name: {s['name']}, Roll: {s['roll']}, Marks: {s['marks']}")
    print()


def search_student():
    roll = input("Enter roll number to search: ")
    
    for s in students:
        if s["roll"] == roll:
            print(f"Found: {s}")
            return
    print("Student not found.\n")


def update_student():
    roll = input("Enter roll number to update: ")
    
    for s in students:
        if s["roll"] == roll:
            s["name"] = input("Enter new name: ")
            s["marks"] = input("Enter new marks: ")
            print("Student updated successfully!\n")
            return
    print("Student not found.\n")


def delete_student():
    roll = input("Enter roll number to delete: ")
    
    for s in students:
        if s["roll"] == roll:
            students.remove(s)
            print("Student deleted successfully!\n")
            return
    print("Student not found.\n")


while True:
    print("----- Student Management System -----")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        search_student()
    elif choice == '4':
        update_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print("Exiting...")
        break
    else:
        print("Invalid choice!\n")