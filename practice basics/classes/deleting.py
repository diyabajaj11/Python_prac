class Student:
    def __init__(self,marks,name):
        self.marks=marks
        self.name=name

s1=Student(87,"piyu")
print(s1.name)
print(s1.marks)

del s1.marks
print(s1)