
class Subject:

    def __init__(self, subject_name, marks):
        self.subject_name = subject_name
        self.marks = marks

    @property
    def subject_name(self):
        return self.__subject_name

    @subject_name.setter
    def subject_name(self, value):
        if not value.strip():
            raise ValueError("Subject name cannot be empty.")

        self.__subject_name = value.strip()

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        value = float(value)

        if value < 0 or value > 100:
            raise ValueError("Marks must be between 0 and 100.")

        self.__marks = value

    def display_subject(self):
        return f"{self.__subject_name}: {self.__marks} marks"
