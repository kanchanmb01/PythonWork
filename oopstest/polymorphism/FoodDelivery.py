class Order:
    def __init__(self,food_price):
        self.food_price=food_price

    def calulate_bill(self):
        return self.food_price
    
class DineInOrder(Order):
    def __init__(self, food_price,service_charge):
        
