from Car import Car
class PetrolCar(Car):

    def __init__(self, brand, model,petrol_capacity):
        super().__init__(brand, model)
        self.petrol_capacity=petrol_capacity

    def get_car_info(self):
         super().get_car_info()
         print(f"It has petrol capacity of {self.petrol_capacity}")

petrol=PetrolCar("HondaCity","Model S","200")
petrol.get_car_info()