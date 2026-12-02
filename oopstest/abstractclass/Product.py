#Create an abstract class Product with constructor (name, price).Add abstract method get_discounted_price().
#Implement in Electronics.
from abc import ABC, abstractmethod
class Product(ABC):
    def __init__(self,name,price):
        self.name=name
        self.price=price

    @abstractmethod
    def get_discounted_price():
        pass

class Electronics(Product):
    def __init__(self, name, price,discount):
        self.name=name
        self.price=price
        self.discount=discount

    def get_discounted_price(self):
        total_price=self.price-(self.price * self.discount/100)
        print(f"Product : {self.name} has discounted price as {total_price}")
       

elect1=Electronics("TV",50000,10)
elect1.get_discounted_price()

elect2=Electronics("Refrigerator",35000,5)
elect2.get_discounted_price()
