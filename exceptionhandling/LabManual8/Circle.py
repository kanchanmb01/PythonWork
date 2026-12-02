from CustomError import CustomError
class Circle:
    def __init__(self,radius):
        self.radius=radius

    def calculate(self):
            try:
                if(self.radius<0):
                    raise CustomError("Negative number is not allowed")
            except CustomError as e:
                 print(f"Custom error: {e}")
            else:
                 area=3.14*self.radius*self.radius
                 diameter= 2*self.radius
                 circumference=2*3.14*self.radius
                 print("area :",area,"\t diameter:",diameter,"\t circumference:",circumference)
            finally:
                 print("in finally block")
            
circle= Circle(3)
circle.calculate()

    
         
    
        
