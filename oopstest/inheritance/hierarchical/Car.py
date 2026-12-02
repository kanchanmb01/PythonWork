class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model

    def get_car_info(self):
        print(f"This car is of {self.brand} and {self.model}")
                     