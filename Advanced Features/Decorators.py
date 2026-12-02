def simple_decorator(func):
    def wrapper():
        print("Before the function is called")
        func()
        print("After the function is called")
    return wrapper

@simple_decorator
def say_hello():
    print("Say Hello!")

#call using decored funtion
say_hello()

print("---------------------------------------------------------------")

def greet_decorator(func):
    def wrapper(name):
        print(f"Hello {name}")
        func(name)
        print("Good bye!")
    return wrapper

@greet_decorator
def greet(name):
    print(f"How are you {name}")

greet("Saee")

print("---------------------------------------------------------------")