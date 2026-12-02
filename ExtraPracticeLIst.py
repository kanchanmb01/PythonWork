# Few more problems of List
#to print all elements of a list using indexing. (use while loop)
listnum = [1,2,3,4,5]
i=0
while i < len(listnum):
    print(listnum[i])
    i+=1

print("-----------------------------------")

#to print the first and last element of a list.
listnum = [1,2,3,4,5]
print("First element:", listnum[0])

print("-----------------------------------")

#to print elements at even index positions in a list.
listnum = [1,2,3,4,5]
print("Elements at even index positions:")
i = 0
while i < len(listnum):
    if i % 2 == 0:
        print(listnum[i])
    i += 1

print("-----------------------------------")

#to change all negative numbers in a list to 0.
listnum = [5, -3, 7, -2, 10]
i = 0
while i < len(listnum):
    if listnum[i] < 0:
        listnum[i] = 0
    i += 1
print("List after changing negative numbers to 0:", listnum)

print("-----------------------------------")

#to multiply every element of a list by 2.
listnum = [1,2,3,4,5]
i = 0
while i < len(listnum):
    listnum[i] = listnum[i] * 2
    i += 1
print("List after multiplying every element by 2:", listnum)

print("-----------------------------------")

#to add an element at the end of a list.
listnum = [1,2,3,4,5]
listnum.append(20)
print("List after adding an element at the end:", listnum)

print("-----------------------------------")

#to insert an element at a specific position in a list. Accept position from user.
position = int(input("Enter position to insert element:"))
element = input("Enter element to insert:")
listnum = [1,2,3,4,5]
listnum.insert(position, int(element))
print("List after inserting element:", listnum)

print("-----------------------------------")

#to delete the first element from a list.
listnum = [1,2,3,4,5]
listnum.pop(0)
print("List after deleting first element:", listnum)

print("-----------------------------------")

#to check whether a given element exists in a list.
element = input("Enter element to check:")
listnum = [1,2,3,4,5]
if int(element) in listnum:
    print(str(element) + " exists in the list.")
else:
    print(str(element) + " does not exist in the list.")

print("-----------------------------------")

#to find the index of a given element in a list without using method.
element = input("Enter element to check:")
listnum = [1,2,3,4,5]
index = -1
for i in range(len(listnum)):
    if listnum[i] == int(element):
        index = i
        break
if index != -1:
    print(str(element) + " found at index " + str(index))
else:
    print(str(element) + " not found in the list.")

print("-----------------------------------")

#to count how many times a given element appears in a list.
element = input("Enter element to check:")
listnum = [1,2,3,4,5,2,2]
count=listnum.count(int(element))
print('Count:' + str(count))

print("-----------------------------------")

#to find min/max/len on string elements in list
listStr = ['grapes','apple','banana','mangoes']
print(min(listStr))
print(max(listStr))
print(len(listStr))

print("-----------------------------------")

#Adding two lists
lt1=[1,2,3]
lt2=[1,2,0]
print(lt1+lt2)

print("-----------------------------------")

#Accepting list elements from user
listNum=[]
for n in range(5):
    num = int(input("enter element"))
    listNum = listNum+[num]

print(listNum)

#-----------------

li=[]
n=int(input("Enter number of elements"))
for i in range(0,n):
    e=int(input("enter element"))
    li.append(e)

print(li)

#-----------------

list_num=input("enter elements").split()
print(list_num)
print(type(list_num))
nums=[]

for i in list_num:
    nums=nums+[int(i)]

print(nums)
print(type(nums))

#output-
#enter elements12 23 45 12
#['12', '23', '45', '12']
#<class 'list'>
#[12, 23, 45, 12]
#<class 'list'>


