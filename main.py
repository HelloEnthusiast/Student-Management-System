# main.py

from student import add_student, view_students, search_student, calculate_average
from file_handler import save_to_file, load_from_file

def main():
    load_from_file()  # Load saved data when program starts

    while True:
        print("====== Student Management System ======")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Calculate Average Marks")
        print("5. Save Data")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            calculate_average()
        elif choice == '5':
            save_to_file()
        elif choice == '6':
            print("\n Exiting Program. Goodbye!\n")
            break
        else:
            print("\n Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
