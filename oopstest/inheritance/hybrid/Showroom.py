#Car is the base class .It has 2 child classes as BMW and Service.showroom class inherits from these 2 classes.

from BMW import BMW
from Service import Service

class Showroom(BMW,Service):
    def availability(self):
        self.car_wheels()
        self.model_info()
        self.service_info()
        print("ONly one BMW car is availble now")

showroom=Showroom()
showroom.availability()

# here also super parent class(Car) method can be called.
showroom.car_wheels()