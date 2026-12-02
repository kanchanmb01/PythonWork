class Calculator:
    
    @staticmethod
    def add(x,y):
        return x+y

    @staticmethod
    def subtract(x,y):
        return x-y

    @staticmethod
    def multiply(x,y):
        return x*y

    @staticmethod
    def divide(x,y):
        return x/y

result=Calculator.add(10,20)
print("Sum=",result)
    
result=Calculator.subtract(50,20)
print("Subtraction=",result)

result=Calculator.multiply(10,20)
print("Multiplication=",result)

result=Calculator.divide(500,13)
print(f"Division={result}")
