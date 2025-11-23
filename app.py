# ui/app.py

import sys
import os

# 🔧 Add project root (one level above ui/) to Python path so imports work
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import streamlit as st
from models.student import Student
from services.manager import StudentManager

st.set_page_config(page_title="Student Management", layout="wide")
st.title("📚 Student Management System")

manager = StudentManager()

menu = st.sidebar.selectbox(
    "Menu",
    ["Add Student", "View Students", "Search", "Update", "Delete", "Filter", "Sort"]
)

# ---------------- ADD ----------------
if menu == "Add Student":
    st.header("➕ Add Student")
    with st.form("add_form"):
        roll = st.text_input("Roll No")
        name = st.text_input("Name")
        age = st.number_input("Age", min_value=1, step=1)
        grade = st.selectbox("Grade", ["A", "B", "C", "D", "F"])
        submitted = st.form_submit_button("Add")
        if submitted:
            try:
                student = Student(roll, name, age, grade)
                success = manager.add_student(student)
                if success:
                    st.success("Student added!")
                else:
                    st.error("Roll number already exists!")
            except Exception as e:
                st.error(f"Error: {e}")

# ---------------- VIEW ----------------
elif menu == "View Students":
    st.header("📄 All Students")
    students = manager.view_students()
    if students:
        st.table(students)
    else:
        st.info("No students found.")

# ---------------- SEARCH ----------------
elif menu == "Search":
    st.header("🔍 Search Student")
    roll = st.text_input("Enter Roll Number")
    if st.button("Search"):
        result = manager.search_student(roll)
        if result:
            st.success("Student found")
            st.json(result)
        else:
            st.error("Student not found!")

# ---------------- UPDATE ----------------
elif menu == "Update":
    st.header("✏️ Update Student")
    roll = st.text_input("Roll No to Update")
    if st.button("Load Student"):
        student = manager.search_student(roll)
        if student:
            with st.form("update_form"):
                name = st.text_input("Name", student.get("Name", ""))
                age = st.number_input("Age", value=int(student.get("Age", 0)), min_value=1, step=1)
                grade = st.selectbox("Grade", ["A", "B", "C", "D", "F"], index=["A","B","C","D","F"].index(student.get("Grade","A")))
                submitted = st.form_submit_button("Update")
                if submitted:
                    updated = manager.update_student(
                        roll,
                        {"Name": name, "Age": age, "Grade": grade}
                    )
                    if updated:
                        st.success("Updated successfully!")
                    else:
                        st.error("Update failed.")
        else:
            st.warning("Student not found.")

# ---------------- DELETE ----------------
elif menu == "Delete":
    st.header("🗑 Delete Student")
    roll = st.text_input("Roll No to Delete")
    if st.button("Delete"):
        deleted = manager.delete_student(roll)
        if deleted:
            st.success("Deleted successfully!")
        else:
            st.error("Student not found.")

# ---------------- FILTER ----------------
elif menu == "Filter":
    st.header("🎯 Filter Students")
    grade = st.selectbox("Filter by Grade", ["All", "A", "B", "C", "D", "F"])
    col1, col2 = st.columns(2)
    with col1:
        min_age = st.number_input("Min Age", min_value=0, value=0, step=1)
    with col2:
        max_age = st.number_input("Max Age", min_value=0, value=100, step=1)

    if st.button("Apply Filter"):
        g = None if grade == "All" else grade
        results = manager.filter_students(g, min_age if min_age else None, max_age if max_age else None)
        if results:
            st.table(results)
        else:
            st.info("No students match the filter criteria.")

# ---------------- SORT ----------------
elif menu == "Sort":
    st.header("📊 Sort Students")
    sort_by = st.selectbox("Sort By", ["Name", "Age", "Grade"])
    sorted_list = manager.sort_students(sort_by)
    st.table(sorted_list)
