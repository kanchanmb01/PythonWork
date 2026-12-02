#Create a class CartItem with attributes item_name and price.
#Overload the + operator to calculate total price of two items.
class CarItem:
    def __init__(self,name,price):
        self.name=name
        self.price=price

    def __add__(self,other):
        total_price=self.price+other.price
        return total_price
    
p1=CarItem("car1",700000)
p2=CarItem("car2",350000)

print(p1+p2)