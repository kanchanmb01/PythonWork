#Single assignment
x=10
y=4.33
name="Alice"
Flag = True
print(x)
print(y)
print(name)
print(Flag)

#Multiple assignment
a,b,c = 1,2,3
print(a,b,c)

#Same value to multiple variables
p =n=q=100
print(p,n,q)

#Assigning multiple type values to multiple variables
s, r, t =12,4.5,"test"
print(s,r,t)

'''Different literals test
as below'''
x=20 #class-int
print(x, type(x))

y1=30.3 #class-float
print(y1,type(y1))

z1=10+20j #class-complex
print(z1,type(z1))
print(z1.real)
print(z1.imag)

t1="test string" #class-str
print(t1,type(t1))

n1=True #class-bool
print(n1,type(n1))
print(n1*10+True)
