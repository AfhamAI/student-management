
students = []

def add_student():
    name = input("Enter student name: ")
    age = input("Enter student age: ")

    student = {
        "id": len(students) + 1,
        "name": name,
        "age": age
    }

    students.append(student)
    print("Student added successfully!")


def show_students():
    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")
    for student in students:
        print(f"ID: {student['id']} | Name: {student['name']} | Age: {student['age']}")


def main():
    while True:
        print("\n===== STUDENT MANAGEMENT =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
