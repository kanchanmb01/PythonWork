#Sequence data types
#Strings
name = "Test string"
print(name,type(name))

#List - Ordered- mutable collection of items
#Ordered- of same datatype
nums=[2,4,6,8,10]
print(nums,type(nums))
print(nums[3])
nums[4]=22 #its mutable hence assigned a new value.
print(nums)

#Ordered- of different datatype.
students = [10,"name",66,'middle name',"surname"]
print(students)

#Tuple-Ordered- immutable collection of items
numtuple = (10,20,30,40,50)
print(numtuple,type(numtuple))
print(numtuple[4])

book = ("Surname",10,'middle name', 20,'name')
print(book,type(book))

#Mapping data types
#Dictionaries-collection of key value pairs.
#Key is unique and immutable.values can be of any data type.
language = {1:"Java",2:"JavaScript",3:"Python"}
print(language,type(language))
print(language[3])

#Set data type
numbers={1,2,3,4,5}
print(numbers)

#Frozen set
fruits = ({"Apple","Mango","Jackfruit"})
print(fruits)
