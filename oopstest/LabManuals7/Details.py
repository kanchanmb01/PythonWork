from abc import ABC,abstractmethod
class Shape(ABC):
    color="Blue"
    @abstractmethod
    def area():
        pass
    @abstractmethod
    def permieter():
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.14 * self.radius * self.radius
    
    def permieter(self):
        return 2 * 3.14 * self.radius
    
    def show_color(self):
        #Accessing inherited data member
        print(f"The circle is of {self.color}")


    
class Rectangle(Shape):
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def area(self):
        return self.length * self.breadth
    
    def permieter(self):
        return 2 * (self.length + self.breadth)
    
    def show_color(self):
        #Accessing inherited data member
        self.color = "Red"
        print(f"The Rectangle is of {self.color}")

    
circle=Circle(4)
rect=Rectangle(3,5)

print(f"Circle Area : {circle.area()}, Permimeter : {circle.permieter()}")
circle.show_color()
print(f"Rectangle Area : {rect.area()}, Permimeter : {rect.permieter()}")
rect.show_color()

        