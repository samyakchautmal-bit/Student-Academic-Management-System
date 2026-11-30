
from abc import ABC, abstractmethod


# Abstract Base Class
class Person(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def display_report(self):
        pass


# Student inherits Person
class Student(Person):

    def __init__(self, roll_number, name, department):
        super().__init__(name)

        self.__roll_number = roll_number
        self.__department = department
        self.__subjects = []

    # Getter methods
    @property
    def roll_number(self):
        return self.__roll_number

    @property
    def department(self):
        return self.__department

    @property
    def subjects(self):
        return list(self.__subjects)

    # Update student details
    def update_details(self, name, department):
        if not name.strip() or not department.strip():
            raise ValueError("Name and department cannot be empty.")

        self.name = name
        self.__department = department

    # Add subject marks
    def add_subject(self, subject):
        for existing in self.__subjects:
            if existing.subject_name.lower() == subject.subject_name.lower():
                raise ValueError("Subject already exists.")

        self.__subjects.append(subject)

    # Calculate average marks
    def calculate_average(self):
        if not self.__subjects:
            return 0

        total = sum(subject.marks for subject in self.__subjects)
        return total / len(self.__subjects)

    # Calculate grade
    def calculate_grade(self):
        average = self.calculate_average()

        if not self.__subjects:
            return "N/A"
        elif average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        elif average >= 40:
            return "E"
        else:
            return "F"

    # Display student report
    def display_report(self):
        print("\n========== STUDENT REPORT ==========")
        print("Roll Number:", self.__roll_number)
        print("Name:", self.name)
        print("Department:", self.__department)

        print("\nSubject Marks:")

        if not self.__subjects:
            print("No subject marks available.")

        for subject in self.__subjects:
            print(subject.display_subject())

        print("\nAverage Marks:", round(self.calculate_average(), 2))
        print("Grade:", self.calculate_grade())
        print("====================================")
