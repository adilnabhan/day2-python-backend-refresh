class Student:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.__age}")

class CollegeStudent(Student):
    def course(self):
        print("Python Django")

s1 = CollegeStudent("Adil", 22)
s1.display()
s1.course()