# student_module.py
# Base Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age:  {self.age}")


# Derived Class 1 - inherits from Person
class Student(Person):
    def __init__(self, name, age, student_id, course, marks):
        super().__init__(name, age)   # call Person's __init__
        self.student_id = student_id
        self.course     = course
        self.marks      = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def display_student(self):
        print("---------- Student Info ----------")
        self.display_info()                        # reuse Person method
        print(f"Student ID: {self.student_id}")
        print(f"Course:     {self.course}")
        print(f"Marks:      {self.marks}")
        print(f"Grade:      {self.calculate_grade()}")
        print("----------------------------------")


# Derived Class 2 - inherits from Student
class GraduateStudent(Student):
    def __init__(self, name, age, student_id, course, marks, research_topic):
        super().__init__(name, age, student_id, course, marks)  # call Student's __init__
        self.research_topic = research_topic

    def display_research(self):
        print("------- Graduate Student Info -------")
        self.display_student()                     # reuse Student method
        print(f"Research Topic: {self.research_topic}")
        print("-------------------------------------")
