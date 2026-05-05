# main.py
from student_module import Student, GraduateStudent

# --- Create a Student object ---
s1 = Student("Ali", 20, "S101", "CS", 85)
s1.display_student()

print()   # blank line for spacing

# --- Create a GraduateStudent object ---
g1 = GraduateStudent("Sara", 25, "G201", "AI", 90, "Machine Learning")
g1.display_research()
