#to print all elements of a tuple using indexing. (use while loop)
tupleNum = (1,2,3,4,5)
i=0
while i < len(tupleNum):
    print(tupleNum[i])
    i+=1

print("-----------------------------------")

#to print the first and last element of a tuple.
tuplenum = (1,2,3,4,5)
print("First element:", tuplenum[0])

print("-----------------------------------")

#to print elements at even index positions in a tuple.
tuplenum = (1,2,3,4,5)
print("Elements at even index positions:")
i = 0
while i < len(tuplenum):
    if i % 2 == 0:
        print(tuplenum[i])
    i += 1

print("-----------------------------------")

#to check whether a given element exists in a list.
element = input("Enter element to check:")
tuplenum = (1,2,3,4,5)
if int(element) in tuplenum:
    print(str(element) + " exists in the tuple.")
else:
    print(str(element) + " does not exist in the tuple.")

print("-----------------------------------")

#to find the index of a given element in a tuple without using method.
element = input("Enter element to check:")
tuplenum = (1,2,3,4,5)
index = -1
for i in range(len(tuplenum)):
    if tuplenum[i] == int(element):
        index = i
        break
    
if index != -1:
    print(str(element) + " found at index " + str(index))
else:
    print(str(element) + " not found in the tuple.")

print("-----------------------------------")

#to count how many times a given element appears in a tuple.
element = input("Enter element to check:")
tnum = (1,2,3,4,5,2,2)
count=tnum.count(int(element))
print('Count:' + str(count))

print("-----------------------------------")

#to find min/max on string elements in tuple
tupleStr = ('grapes','apple','banana','mangoes')
print(min(tupleStr))
print(max(tupleStr))

print("-----------------------------------")

#to find min/max on number elements in tuple
tupleNumber=(34,67,87,35,12,98)
print(min(tupleNumber))
print(max(tupleNumber))

print("-----------------------------------")

#Write a program to count how many even and odd numbers are in the tuple.
tnum = (1,2,3,4,5,2,2)
cntEven=0
cntOdd=0

for i in range(len(tnum)):
    if tnum[i]%2==0:
        cntEven+=1
    else:
        cntOdd+=1
print("Number of even number",cntEven)
print("Number of odd number",cntOdd)

print("-----------------------------------")

#Find the second largest element in a tuple
numbers = (10, 25, 8, 30, 15)

sorted_nums = sorted(numbers)   # Sorts in ascending order
second_largest = sorted_nums[-2]  # Second last element
print('second largest element:',second_largest)

print("-----------------------------------")

#Write a program to print the tuple in reverse order without slicing.
numbers = (10, 25, 8, 30, 15)
rev = tuple(reversed(numbers))
print(rev)

print("-----------------------------------")

#A tuple contains different types of elements such as integers and strings.
#Write a Python program to calculate the sum and average of only the integer elements present in the tuple.
t = (50, "Ram", "Seed Infotech", 48, 15, 63)
sum=0
avg=0
cnt=0
for i in range(len(t)):
    if type(t[i]) == int:
        sum+=t[i]
        cnt+=1
        
avg=sum/cnt
print('Sum=',sum,'Average=',avg)

print("-----------------------------------")

#concetenation of tuple
t1=(1,2,3)
t2=(4,5,6)
t3=t1+t2
print('concetenation:',t3)

#repetition
print(t1*2)

print("-----------------------------------")

#packing
packed_tuple=1,"Hi There!"
print(packed_tuple)

#unpacking
employee='Kia',25,'Software Engineer'
name,age,designation=employee
print("name:",name,"\t age:",age,"\t designation:",designation)

print("-----------------------------------")

#check count() and index() methods
test_tuple=(1,2,3)
count = test_tuple.count(2)
print(count)

fruits=("mango","apple","grapes")
index=fruits.index("grapes")
print(index)

#Find occurrences in tuple
t=(10,20,30,20,40,20)
first = t.index(20)
print(first)
second=t.index(20,first+1)
print(second)
third = t.index(20,second+1)
print(third)

print("-----------------------------------")

#convert list to tuple
test_list = [10,20,30,40]
t_tuple = tuple(test_list)
print(t_tuple)

#convert tuple to list
test_tuple=(11,22,33)
t_list = list(test_tuple)
print(t_list)

print("-----------------------------------")

#User input in tuple
test_tuple=()
size=int(input("Enter number of elements in tuple"))

for x in range(size):
    n=int(input("Enter element:"))
    test_tuple = test_tuple + (n,)

print(test_tuple)

#second way
values=input("enter elements in tuple:").split()
t = tuple(values)
print(t)


# User enters: 1 2 3 4 5
user_input = input("Enter numbers separated by spaces: ")

# Convert to tuple of integers
int_tuple = tuple(map(int, user_input.split()))
#- map(int, user_input.split()) → applies int() to each element of the list.

print("Your tuple:", int_tuple)

print("-----------------------------------")











