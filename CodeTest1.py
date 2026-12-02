try:

    x = int("abc")

except (ValueError, TypeError):

    print("Caught exception")

emptydict={}
print(type(emptydict))

#num=int("Enter input")
for num in range(6):
    print(num, end='\t') 

#num=int(input("Enter no"))
#for i in range(1,10):
#    print(num*i,end="\t")

x=75
def myfun():
    global x
    x=x+1
    print(x)

myfun()
print(x)

str="language"
print(str[1:4],str[4:-1],str[::-1])

x=50
def fun1():
    x=25
    print(x+1)

fun1()
print(x+2)

s1=2,4,6,8
print(s1)

a=[1,2]
b=[4,9]
print(a+b)
color=['red','white','orange','blue']
for item in color:
    print(item, end="\t")

for i in range(0,len(color)):
    print(color[i],end="\t")

try:
    length=int(input("enter length"))
    breadth=int(input("enter breadth"))
    area=length*breadth
    print(area)
except TypeError as type_error:
    print(type_error)

 
def  find_sum( **x ):

    result = 0

    for num in x:

        result = result + num

    print("Sum = ", result)
