
class Attendance:

    def __init__(self):
        self.records = {}

    # Record attendance
    def record_attendance(self, roll_number, status):
        status = status.strip().capitalize()

        if status not in ["Present", "Absent"]:
            raise ValueError("Status must be Present or Absent.")

        if roll_number not in self.records:
            self.records[roll_number] = {
                "Present": 0,
                "Absent": 0
            }

        self.records[roll_number][status] += 1

    # Calculate attendance percentage
    def calculate_percentage(self, roll_number):
        if roll_number not in self.records:
            return 0

        present = self.records[roll_number]["Present"]
        absent = self.records[roll_number]["Absent"]

        total = present + absent

        if total == 0:
            return 0

        return (present / total) * 100

    # Display attendance
    def display_attendance(self, roll_number):
        if roll_number not in self.records:
            print("No attendance records found.")
            return

        record = self.records[roll_number]

        present = record["Present"]
        absent = record["Absent"]
        percentage = self.calculate_percentage(roll_number)

        print("\n======= ATTENDANCE REPORT =======")
        print("Roll Number:", roll_number)
        print("Present:", present)
        print("Absent:", absent)
        print("Total Classes:", present + absent)
        print("Attendance Percentage:", round(percentage, 2), "%")
        print("================================")
