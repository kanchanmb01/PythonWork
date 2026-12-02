class Prodcut:
    def __init__(self,name,price):
        self.name=name
        self.price=price

    def __eq__(self,other):
        return self.price == other.price
    
p1=Prodcut("LG TV",40000)
p2=Prodcut("Sony TV",35000)

print(p1==p2) #False
