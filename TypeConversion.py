#Implicit Type conversion

num_int = 10
num_float = num_int +3.14
print(num_float,type(num_float))

#Explicit type conversion
y=int(7.5)
print(y,type(y))

z=int("89")
print(z,type(z))

x=str(2)
print(x,type(x))

text="hello"
text_list = list(text)
print(text_list,type(text_list))

c=complex(10,20)
print(c)

s1="Hello"
s2='World'
print(s1+' '+s2)

n=10
m=20
print(n+m)

#Boolean test
value=0
is_true = bool(value)
print(is_true)


pairs=[("name","Alice"),("Age",25)]
person=dict(pairs)
print(person)


