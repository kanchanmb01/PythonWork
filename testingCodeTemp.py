#listStr = ['grapes','apple','banana','mangoes']
#print(min(listStr))
#print(max(listStr))

#myTuple =(1,2,4,5)
#count =0
#for x in myTuple:
#    count+=1
#print('size of tuple:',count)
#concetenation of tuple
t1=(1,2,3)
t2=(4,5,6)
t3=t1+t2
print('concetenation:',t3)

packed_tuple=1,"Hi There!"
print(packed_tuple)

employee='Kia',25,'Software Engineer'
name,age,designation=employee
print("name:",name,"\t age:",age,"\t designation:",designation)

#convert list to tuple
test_list = [10,20,30,40]
t_tuple = tuple(test_list)
print(t_tuple)

#convert tuple to list
test_tuple=(11,22,33)
t_list = list(test_tuple)
print(t_list)

# User enters: 1 2 3 4 5
#user_input = input("Enter numbers separated by spaces: ")

# Convert to tuple of integers
#int_tuple = tuple(map(int, user_input.split()))

#print("Your tuple:", int_tuple)


set1 = {5,10,15,20}
print(set1)

set1.remove(5)
print(set1)

d1={}
print(d1,type(d1))
d2=dict()
print(dict)
d3={1:"test1",2:"test2",3:"test3",4:"test4",5:"test5"}
print(d3)
cities=dict({"India":"Delhi","Italy":"Rome","France":"Paris","England":"London","Japan":"Tokyo","China":"Beijing"})
print(cities)


test_char = "123 is test string"
sentence=test_char.title()
print(sentence)

print(test_char.lower())

number='-246'
print(number.zfill(7))
number='+523'
print(number.zfill(6))
number='--random'+'text'
print(number.zfill(20))
