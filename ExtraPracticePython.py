#test default args function

def add_sum1(n1=2,n2=3):
    sum=n1+n2
    return sum

print('sum:',add_sum1(5,7))#with args passed explicityly -12
print('sum:',add_sum1(8))#with only n1 passed explicityly-11
print('sum:',add_sum1())#with NO args passed explicityly-5

print("------------------------------------")

def add_sum2(n1,n2=2,n3=4):
    sum=n1+n2+n3
    return sum
print('sum:',add_sum2(8)) #n1 passed -14
print('sum:',add_sum2(5,7)) # n1,n2 passed-16
#print('sum:',add_sum2()) #TypeError: add_sum2() missing 1 required positional argument: 'n1'

print("------------------------------------")

#**kwargs variable length arguments

def display_info(**data):
    for key,value in data.items():
        print("{} is {}".format(key,value))

display_info(firstname='test',lastname='surname',age=22)

print(2 ** 3)# -power function -8
print(10%3)
