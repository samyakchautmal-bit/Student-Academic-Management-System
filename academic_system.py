
import csv
import json
import os

from student import Student
from subject import Subject
from attendance import Attendance


class AcademicSystem:

    STUDENT_FILE = "students.csv"
    ATTENDANCE_FILE = "attendance.csv"

    def __init__(self):
        self.students = {}
        self.attendance = Attendance()

        self.load_students()
        self.load_attendance()

    # Add student
    def add_student(self, student):
        roll = student.roll_number

        if not roll.strip():
            raise ValueError("Roll number cannot be empty.")

        if roll in self.students:
            print("Student already exists.")
            return

        self.students[roll] = student
        self.save_students()

        print("Student added successfully.")

    # Search student
    def search_student(self, roll):
        student = self.students.get(roll)

        if student:
            print("\nStudent Found!")
            print("Roll Number:", student.roll_number)
            print("Name:", student.name)
            print("Department:", student.department)
        else:
            print("Student not found.")

    # Update student
    def update_student(self, roll, name, department):
        student = self.students.get(roll)

        if student:
            student.update_details(name, department)
            self.save_students()
            print("Student updated successfully.")
        else:
            print("Student not found.")

    # Delete student
    def delete_student(self, roll):
        if roll in self.students:
            del self.students[roll]
            self.attendance.records.pop(roll, None)

            self.save_students()
            self.save_attendance()

            print("Student deleted successfully.")
        else:
            print("Student not found.")

    # Display all students
    def display_all_students(self):
        if not self.students:
            print("No student records available.")
            return

        print("\n======= ALL STUDENTS =======")

        for student in self.students.values():
            print(
                student.roll_number,
                student.name,
                student.department,
                "Average:", round(student.calculate_average(), 2),
                "Grade:", student.calculate_grade()
            )

    # Record attendance
    def record_attendance(self, roll, status):
        if roll not in self.students:
            print("Student not found.")
            return

        self.attendance.record_attendance(roll, status)
        self.save_attendance()

        print("Attendance recorded successfully.")

    # Display attendance
    def display_attendance(self, roll):
        if roll not in self.students:
            print("Student not found.")
            return

        self.attendance.display_attendance(roll)

    # Generate academic report
    def display_report(self, roll):
        student = self.students.get(roll)

        if student:
            # Polymorphism: calls Student's report method
            student.display_report()
            self.attendance.display_attendance(roll)
        else:
            print("Student record not found.")

    # Save student records in CSV
    def save_students(self):
        try:
            with open(self.STUDENT_FILE, "w", newline="") as file:
                fieldnames = [
                    "roll_number",
                    "name",
                    "department",
                    "marks"
                ]

                writer = csv.DictWriter(
                    file,
                    fieldnames=fieldnames
                )

                writer.writeheader()

                for student in self.students.values():
                    marks = [
                        {
                            "subject_name": subject.subject_name,
                            "marks": subject.marks
                        }
                        for subject in student.subjects
                    ]

                    writer.writerow({
                        "roll_number": student.roll_number,
                        "name": student.name,
                        "department": student.department,
                        "marks": json.dumps(marks)
                    })

        except OSError as error:
            print("Error saving student records:", error)

    # Load student records from CSV
    def load_students(self):
        if not os.path.exists(self.STUDENT_FILE):
            return

        try:
            with open(self.STUDENT_FILE, "r", newline="") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    student = Student(
                        row["roll_number"],
                        row["name"],
                        row["department"]
                    )

                    marks = json.loads(row["marks"])

                    for item in marks:
                        subject = Subject(
                            item["subject_name"],
                            item["marks"]
                        )
                        student.add_subject(subject)

                    self.students[student.roll_number] = student

        except (OSError, ValueError, KeyError,
                TypeError, json.JSONDecodeError) as error:
            print("Error loading student records:", error)

    # Save attendance in CSV
    def save_attendance(self):
        try:
            with open(
                self.ATTENDANCE_FILE, "w", newline=""
            ) as file:

                writer = csv.writer(file)

                writer.writerow([
                    "roll_number",
                    "present",
                    "absent"
                ])

                for roll, record in self.attendance.records.items():
                    writer.writerow([
                        roll,
                        record["Present"],
                        record["Absent"]
                    ])

        except OSError as error:
            print("Error saving attendance:", error)

    # Load attendance from CSV
    def load_attendance(self):
        if not os.path.exists(self.ATTENDANCE_FILE):
            return

        try:
            with open(
                self.ATTENDANCE_FILE, "r", newline=""
            ) as file:

                reader = csv.DictReader(file)

                for row in reader:
                    roll = row["roll_number"]

                    if roll not in self.students:
                        continue

                    present = int(row["present"])
                    absent = int(row["absent"])

                    if present < 0 or absent < 0:
                        raise ValueError("Invalid attendance count.")

                    self.attendance.records[roll] = {
                        "Present": present,
                        "Absent": absent
                    }

        except (OSError, ValueError, KeyError, TypeError) as error:
            print("Error loading attendance:", error)
