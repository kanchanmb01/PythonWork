from Car import Car
class ElectrnicCar(Car):

    def __init__(self,brand,model,battery_capacity):
        super().__init__(brand,model)
        self.battery_capacity=battery_capacity

    def get_car_info(self):
        super().get_car_info()
        print(f"It has batter capacity of {self.battery_capacity}")

electronic=ElectrnicCar("Tesla","Model V",100)
electronic.get_car_info()
