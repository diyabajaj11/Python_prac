class Car:
    color="black"
    @staticmethod
    def start():
        print("car started")

    @staticmethod
    def stop():
        print("car stop")


class Toyata_car(Car):
    def __init__(self,brand):
        self.brand=brand

class Hyryder(Toyata_car):
    def __init__(self,type):
        self.type=type
        

car1=Hyryder("h1")
# print(car1.brand)
print(car1.start())
# print(car1.color)   
# print(car1.type)