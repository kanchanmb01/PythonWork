from CustomError import CustomError
class Test1:
    def __init__(self,number):
        self.number=number
    
    def check_number(self):
        try:
            if(self.number%2!=0):
                raise CustomError("Custom Error : Number is odd")
            else:
                print("Number is even")
        except CustomError as e:
            print(e)

x=int(input("Enter number"))
obj=Test1(x)
obj.check_number()
