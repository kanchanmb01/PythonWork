class Box:
    length=None
    breadth=None

    def set_dimensions(self,length,breadth):
        self.length=length
        self.breadth=breadth
        return f"Length={self.length}\t Breadth={self.breadth}"

    def calculate_area(self):
        area=self.length * self.breadth
        return area


#Creating Box class object
boxObj = Box()
    #x=int(input("Enter length:"))
    #y=int(input("Enter breadth:"))

x,y=10,20
    
boxObj.set_dimensions(x,y)
area_rect = boxObj.calculate_area()
print("Rectangle area:",area_rect)
    
