#Creating new set with different ways

set1={1,2,3}
print(set1, type(set1))

t_list =[10,20,30]
set2=set(t_list)
print(set2)

# empty set with class Dict
empty_set={}
print(type(empty_set))

#empty set with set() constructor
empty_set1=set()
print(type(empty_set1))

print("-----------------------------------")

#Adding elements in set
a= {11,12,14}
a.add(18)
print(a)

a.add(12)#ignore the duplicate and return as it is.no error
print(a)

#This will throw error as list is mutuable.
#a.add([22,44])
#print(a)

a.add((22,33)) # adding as tuple
print(a)
#output-{11, 12, (22, 33), 14, 18}

print("-----------------------------------")

#Updating set elements
a.update((22,33),{11,16,18})
print(a)
#output-{33, 11, 12, (22, 33), 14, 16, 18, 22}

#Difference Between add() and update()
#add(x) -Adds single element {1, 2, 3} 
#update() - Adds multiple elements - {1, 2, 3, 4} 

#If you want to insert just one element, use .add().
#If you want to merge in multiple elements (list, tuple, set, etc.), use .update().

print("-----------------------------------")

#Remove elements from set
set1 = {5,10,15,20}
print(set1)

set1.remove(5) # remove throws errror if element is not present in set
print(set1)

set1.discard(22) #no error though 22 element is not present in set.
print(set1)

removed_ele =set1.pop() #Randomly delete any element
print("popped",removed_ele)
print(set1)

set1.clear() #Remove all elements
print(set1)

print("-----------------------------------")

#Iteration through set
fruits = {"mangos","apples","grapes"}
for x in fruits:
    print(x,end="\t")

print("-----------------------------------")

#set operators
a={0,2,4,6,8}
b={1,2,3,4,5}

print(a|b) #union
print(a&b) #intersection
print(a-b) #difference
print(a^b) #uncommon

s1={1,2,3}
s2={1,2,3,4,5}
s3={6,7,8}
print(s1.issubset(s2))
print(s2.issuperset(s1))
print(s1.isdisjoint(s3))

#Frozenset
days={'mon','tues','wed'}
fset=frozenset(days)

print(fset)

#This will throw error as frozenset is immutable so can not add elements
#fset.add('sun')
#print(fset)
