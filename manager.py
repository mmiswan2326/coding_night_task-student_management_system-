# services/manager.py
import csv
import os
from models.student import Student

class StudentManager:
    def __init__(self, filename="students.csv"):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["Roll No", "Name", "Age", "Grade"])

    # ---- CREATE ----
    def add_student(self, student: Student):
        if self.search_student(student.get_roll_no()):
            return False, f"Student with roll no {student.get_roll_no()} already exists!"
        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(student.to_list())
        return True, "Student added successfully!"

    # ---- READ ----
    def view_students(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as file:
            reader = csv.DictReader(file)
            return list(reader)

    # ---- SEARCH ----
    def search_student(self, roll_no):
        students = self.view_students()
        for student in students:
            if student["Roll No"] == str(roll_no):
                return student
        return None

    # ---- UPDATE ----
    def update_student(self, roll_no, updated_data):
        students = self.view_students()
        updated = False
        for student in students:
            if student["Roll No"] == str(roll_no):
                student.update({
                    "Name": updated_data["name"],
                    "Age": updated_data["age"],
                    "Grade": updated_data["grade"]
                })
                updated = True

        if updated:
            with open(self.filename, "w", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=["Roll No", "Name", "Age", "Grade"])
                writer.writeheader()
                writer.writerows(students)
            return True, "Student updated successfully!"
        else:
            return False, "Student not found."

    # ---- DELETE ----
    def delete_student(self, roll_no):
        students = self.view_students()
        new_students = [s for s in students if s["Roll No"] != str(roll_no)]
        if len(new_students) == len(students):
            return False, "Student not found."
        with open(self.filename, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["Roll No", "Name", "Age", "Grade"])
            writer.writeheader()
            writer.writerows(new_students)
        return True, "Student deleted successfully!"

    # ---- FILTER ----
    def filter_students(self, grade=None, min_age=None, max_age=None):
        students = self.view_students()
        results = []
        for s in students:
            if grade and s["Grade"].upper() != grade.upper():
                continue
            if min_age and int(s["Age"]) < min_age:
                continue
            if max_age and int(s["Age"]) > max_age:
                continue
            results.append(s)
        return results

    # ---- SORT ----
    def sort_students(self, by="Name"):
        students = self.view_students()
        return sorted(students, key=lambda x: x[by])
