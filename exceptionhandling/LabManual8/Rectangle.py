class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth

    def calculate_area(self):
        try:
            area= self.length * self.breadth
            print("Area of rectangle:",area)
        except ValueError as e:
            print("Value Error occurred",e)
        except TypeError as e:
            print("Type Error occurred",e)
        except Exception as e:
            print("Some error occurred",e)
        finally:
            print("In finally block")

x=int(input("Enter length"))
y=int(input("Enter breadth"))
rect=Rectangle(x,y)
rect.calculate_area()