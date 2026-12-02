from NegativeValueError import NegativeValueError
from CustomError import CustomError
class FindSquare:
    def __init__(self,number):
        self.number=number
    
    def find_square(self):
        try:
            if(self.number<0):
                raise NegativeValueError(self.number)
            result= self.number**2
            print(f"Square of {self.number} is {result}")
        except NegativeValueError as e:
            print(e)
        except CustomError as e:
            print("Custom error as char no allowed",e.msg)
        finally:
            print("in finally block")

x= int(input("Enter a number"))
obj=FindSquare(x)
obj.find_square()
