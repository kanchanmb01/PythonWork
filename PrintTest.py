#Different Print tests
day=10
month=10
year=2024
print(day,month,year,sep='-')

n1=22
n2=44
sum=n1+n2
print("Sum of " + str(n1) +" and " + str(n2) + " is "+str(sum))

result= "Addition of %d and %d = %d"%(n1,n2,sum)
print(result)

name='Alice'
age=25

#By Positional argument
print("Name:{} , Age:{}".format(name,age))

#By Indexing place holder
print("Name:{0},Age:{1}".format(name,age))

#By Named place holder
print("Name: {name},Age:{age}".format(name="Jack",age=20))

#f-string
print(f"Name-{name} Age-{age}")

print('Division = %0.2f}'%(10/3))
print('Division = %f}'%(10/3))

print('Division={:.3f}'.format(10/3))

print(f'Division={10/3:.2f}')
