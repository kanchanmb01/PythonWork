def test(n1,n2=3,n3=8):
    sum = n1+n2+n3
    return sum

sum= test(n1=7)
print(str(sum))

print("------------------------------------------------------")
def outer():
    count=10
    def inner():
        nonlocal count
        count+=1
        print("In inner ",count)
    print("In outer",count)
    inner()
   
outer()


print("------------------------------------------------------")

counter=0
def outer_fn():
    print("In outer",counter)
    def inner_fn():
        global counter
        counter+=1
        print("inside inner=",counter)
    inner_fn()

outer_fn()
print("outside1=",counter)
outer_fn()
print("outside1=",counter)

print("------------------------------------------------------")

greet=lambda:print("Hi")
greet()

greet=lambda name:print("Hi there",name)
greet("kanchan")


print("------------------------------------------------------")

x = "123"
print(int(x) + 1)
print(2 ** 3)
print("Python" * 2)

def func(x=5):
    return x + 2
print(func())

d = {'a': 1, 'b': 2}
print(list(d.keys())[1])
print(d.keys())

x = [1, 2, 3]
y = x * 2
print(y) #[1,2,3,1,2,3]
y[0] = 0
print(y)#[0,2,3,1,2,3]

x=(1,2,3)
print(x)
#x[0]=0 # This is not possible because tuples are imuutable hence can not assign the item which throws TypeError.

x = [1, 2, 3]; 
#x[3] = 4 #index out of range error
print(x)

x = {1, 2, 3}; x.add(4)
print(x)

x = {1: 'a'}; 
x[2] = 'b'
print(x)

d = {1: 'a', 2: 'b'}
d.update({2: 'c', 3: 'd'})
print(d)

a = [1, 2, 3]
b = a
b += [4, 5]
print(a)

x = (1, 2, [3, 4])
x[2].append(5)
print(x)

t = (1, 2, 3)
t += (4,)
print(t)

x = {1, 2, 3, 4}
y = x
y.remove(3)
print(x) #{1, 2, 4}
#y = x makes y point to the same set object as x. They are not copies; both variables reference the same set in memory.
#y.remove(3) removes the element 3 from that set. Since x and y are the same object, the change is reflected in both

#y=x.copy() #This will become y independent copy of x.


emptydict = {}

print(type(emptydict))  

print(True + 9)

print(4 * 2 ** 4 * 2)