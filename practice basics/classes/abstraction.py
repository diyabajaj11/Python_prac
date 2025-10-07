class Car:
    def __init__(self):
        self.acc=False
        self.brk=False
        self.cluth=False
    
    def start(self):
        self.cluth=True
        self.brk=True
        print("car started")

c1=Car()
c1.start()