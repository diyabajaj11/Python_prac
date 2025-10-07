class Student:
    def __init__(self,fullname,marks):
        self.name=fullname
        self.marks=marks

    def hello(self):
        print("helloooo",self.name)

    def get_marks(self):
        return self.marks


s1=Student("lajsk",98)
s1.hello()
print(s1.get_marks())