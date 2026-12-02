from CustomError import CustomError
class Age:
    def __init__(self,age):
        self.age=age

    def check_age(self):
        try:
            if(self.age<0):
                raise CustomError("Invalid age")
        except CustomError as e:
            print(f"Value Error : {e}")
        finally:
            print("In finally block")

age=Age(-7)
age.check_age()