def square(x):
    return x * x
def cube(y):
    return y*y*y

def apply_function(func,value):
    return func(value)

print(apply_function(square,5)) #Square function called
print(apply_function(cube,3)) # cube function called

print("===============================================")

def multipler(n):
    def inner(y):
        return y*n
    return inner

double=multipler(2)
triple=multipler(3)

print(double(5))
print(triple(5))

print("===============================================")

nums = [1, 2, 3, 4]
squares = list(map(lambda x: x**2, nums))
print(squares)  # [1, 4, 9, 16]

print("===============================================")

nums = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)  # [2, 4, 6]

print("===============================================")

from functools import reduce
nums = [1, 2, 3, 4]
product = reduce(lambda x, y: x * y, nums)
print(product)  # 24

print("===============================================")

def square(num):
    return num**2

numbers=[1,2,3]
result=list(map(square,numbers))
print(result)

result=list(map(lambda y:y**2,numbers))
print(result)