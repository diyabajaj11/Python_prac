class Student:

    name="diya"
    def __init__(self,marks):
        self.marks=marks
    
    def average(self):
        sum=0
        for val in self.marks:
            sum+=val
        print("average is:",sum/3)

    @staticmethod
    def hello():
        print("hellooo")
        

s1=Student([98,89,90])
print(s1.name)
print(s1.marks)
s1.average()
s1.hello()