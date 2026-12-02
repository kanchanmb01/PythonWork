#Arithmatic
x=9
y=2

floorVal=x//y
print(floorVal)

moduloVal=x%y
print(moduloVal)

powerVal = x**y
print(powerVal)

print("---------------------------")

#Special Operators - Identity
m=5
n=6
print(m is n)  #False
print(m is not n) #True
print("---------------------------")

a=[1,2,3]
b=a
c=[1,2,3]
print(a is b) #True
print(a is c) #False
print(a == c) #True

print(a is not c) #True
print("---------------------------")

s1='seed'
s2='seed'
s3='seed test'
s4='SEED'
print(s1 is s2) #True
print(s1 is not s2) #False

print(s1 is s3) #False
print(s1 is s4) #False
print("---------------------------")

#Special Operators - Membership
print("Membership operator test")
message = "Hello There"
lang = {1:"Python",2:"Java"}

print('H' in message) # True
print('Hello' not in message) #False

print(1 in lang) #True
print('Java' in lang) #False

