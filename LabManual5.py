#1.To sum all the items in a list

listNum = [1,2,3,4,5,6]
sum=0
for x in listNum:
    sum+= x
print("Sum of elements in a list=" + str(sum))

print("-----------------------------------")

#Remove duplicates from list.

mylist = [1, 2, 2, 3, 4, 4, 5]
uniquelist = []
for item in mylist:
    if item not in uniquelist:
        uniquelist.append(item)
print(uniquelist) 

print("-----------------------------------")

#3.To check if given element is available in the list of Strings.

inpFruit = input("Enter fruit name to check if its available:")
fruits = ["banana","apple","watermelon","grapes","cherry"]
present = False
for fruit in fruits:
    if fruit == inpFruit:
        present = True
        break

if present :   
    print(inpFruit + " is available in list")
else:
    print(inpFruit + " is NOT available in list")

print("-----------------------------------")

#4.To find how many times element occurred in a list.
mylist = [1, 2, 2, 3, 4, 4, 5]
num = input("Enter number to find occurence:")
count =0;
for item in mylist:
    if item == int(num):
        count+=1

print('Count:' + str(count))

print("-----------------------------------")

#6.program to find size of tuple.
myTuple =(1,2,4,5)
count =0
for x in myTuple:
    count+=1
print('size of tuple:',count)

print("-----------------------------------")

#7.to find max and min elements from tuple.
myTuple = (2,7,1,8,10)
print(max(myTuple))
print(min(myTuple))


print("-----------------------------------------------------------------")


#sharpen your pencil with list
#1.convert list into capital case.
listDays = ['monday','tuesday','wednesday','thursday','friday','saturday','sunday']
for i in range(len(listDays)):
    listDays[i] = listDays[i].upper()
print(listDays)

print("-----------------------------------")

#2.find occurrence of elements in list
words=['Ram','Krishna','Jaydev','Ram','Balbhim']
count=0
for i in range(len(words)):
    if words[i]=='Ram':
        count+=1
print(count)

print("-----------------------------------")

#3.find out output for following
s1='It is super day!'
s2=s1[:]
s3=s1[::]
s4=s1[::-1]
print(s2,s3,s4, end="\t")

print("-----------------------------------")

#5.code to create a dictionary of 5 elements and display them.
d1={}
print(d1,type(d1))

d2=dict()
print(dict) #<class 'dict'>

d3={1:"test1",2:"test2",3:"test3",4:"test4",5:"test5"}
print(d3)

cities=dict({"India":"Delhi","Italy":"Rome","France":"Paris","England":"London","Japan":"Tokyo","China":"Beijing"})
print(cities)

print("-----------------------------------")









