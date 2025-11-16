# student.py

students = []

def add_student():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    marks1 = float(input("Enter marks in English: "))
    marks2 = float(input("Enter marks in Math: "))
    marks3 = float(input("Enter marks in Science: "))

    student = {
        "name": name,
        "roll": roll,
        "marks": [marks1, marks2, marks3]
    }
    students.append(student)
    print("\n Student added successfully!\n")

def view_students():
    if not students:
        print("\n No students available.\n")
    else:
        print("\n--- Student List ---")
        for s in students:
            print(f"Roll: {s['roll']}, Name: {s['name']}, Marks: {s['marks']}")
        print()

def search_student():
    roll = input("Enter roll number to search: ")
    found = False
    for s in students:
        if s["roll"] == roll:
            print(f"\n Found: {s['name']} - Marks: {s['marks']}\n")
            found = True
            break
    if not found:
        print("\n Student not found.\n")

def calculate_average():
    roll = input("Enter roll number: ")
    for s in students:
        if s["roll"] == roll:
            avg = sum(s["marks"]) / len(s["marks"])
            print(f"\nAverage marks of {s['name']}: {avg:.2f}\n")
            return
    print("\n Student not found.\n")
