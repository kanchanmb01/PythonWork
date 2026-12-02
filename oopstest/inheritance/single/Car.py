from Vehicle import Vehicle
class Car(Vehicle):
    def car_info(self):
        print("Inside Car Info")

car= Car()
car.car_info()
car.vehicle_info()