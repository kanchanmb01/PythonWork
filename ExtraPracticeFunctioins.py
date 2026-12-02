#1.Write a function outer() that defines another function inner() which prints "Hello from inner". Call inner() inside outer().

def outer_function():
    print("Hello from outer")
    def inner_function():
        print("Hello from Inner")

    inner_function()

#call outer function
outer_function()

print("--------------------------------------------")

#2.Write a function calculate() that contains two nested functions:add(a, b) and multiply(a, b)
# Call both inside calculate() and print results.

def calculate():
    def add(a,b):
        sum = a+b
        return sum

    def multiply(a,b):
        product=a*b
        return product

    print("Addition:",add(2,3))
    print("product:",multiply(3,4))
    
#call outer fucntion
calculate()
    
print("--------------------------------------------")

#3.Create a function message(name) that contains a nested function greet() which prints : Hello <name>

def message(name):
    def greet():
        print("Hello",name)
    greet()

#call outer function
message("Kanchan")

print("--------------------------------------------")

#4.Write a function where inner function returns a value instead of printing.

def outer_1():
    def inner_1():
        msg="Hello There!"
        return msg

    display_msg=inner_1()
    print(display_msg)

#call outer function
outer_1()

print("--------------------------------------------")

#5.Write a function outer() that defines a variable x = 10 and an inner function that prints x.
# And outer() returns the inner function and call it later.

def outer_2():
    x=10
    def inner_2():
        print("value of x:",x)

    return inner_2

#call outer function
f=outer_2()
f()

print("--------------------------------------------")

#6.Create a function multiplier(n) that returns another function which multiplies its input by n.

print("Enter multipler:")
n=int(input())

def multiplier(n):
    number=6
    return mult_funct_1(number,n)

def mult_funct_1(input_number,n):
    print(input_number * n)

multiplier(n)

print("--------------------------------------------")
    
    













