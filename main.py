
from academic_system import AcademicSystem
from student import Student
from subject import Subject


def main():
    system = AcademicSystem()

    while True:
        print("\n===================================")
        print(" STUDENT ACADEMIC MANAGEMENT SYSTEM")
        print("===================================")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Add Subject Marks")
        print("6. Calculate Average and Grade")
        print("7. Record Attendance")
        print("8. Display Attendance")
        print("9. Display All Students")
        print("10. Generate Academic Report")
        print("11. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                roll = input("Enter Roll Number: ")
                name = input("Enter Student Name: ")
                department = input("Enter Department: ")

                student = Student(roll, name, department)
                system.add_student(student)

            elif choice == 2:
                roll = input("Enter Roll Number: ")
                system.search_student(roll)

            elif choice == 3:
                roll = input("Enter Roll Number: ")
                name = input("Enter New Name: ")
                department = input("Enter New Department: ")
                system.update_student(roll, name, department)

            elif choice == 4:
                roll = input("Enter Roll Number: ")
                system.delete_student(roll)

            elif choice == 5:
                roll = input("Enter Roll Number: ")
                student = system.students.get(roll)

                if student:
                    subject_name = input("Enter Subject Name: ")
                    marks = float(input("Enter Marks (0-100): "))

                    subject = Subject(subject_name, marks)
                    student.add_subject(subject)
                    system.save_students()
                    print("Subject marks added successfully.")
                else:
                    print("Student not found.")

            elif choice == 6:
                roll = input("Enter Roll Number: ")
                student = system.students.get(roll)

                if student:
                    print("Average:", student.calculate_average())
                    print("Grade:", student.calculate_grade())
                else:
                    print("Student not found.")

            elif choice == 7:
                roll = input("Enter Roll Number: ")
                status = input("Enter Attendance (Present/Absent): ")
                system.record_attendance(roll, status)

            elif choice == 8:
                roll = input("Enter Roll Number: ")
                system.display_attendance(roll)

            elif choice == 9:
                system.display_all_students()

            elif choice == 10:
                roll = input("Enter Roll Number: ")
                system.display_report(roll)

            elif choice == 11:
                print("Thank you for using the system!")
                break

            else:
                print("Invalid choice. Please select 1-11.")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

        except Exception as error:
            print("An error occurred:", error)


if __name__ == "__main__":
    main()
