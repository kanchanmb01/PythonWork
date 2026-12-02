#Sharpen ur pencil
#1-Print all number from 0 to 6 except 3 and 6

for num in range(0,7):
    if(num==3):
        continue
    if(num==6):
        continue
    print(num,end="\t")

print("\n---------------------------------")

#2-Print multiplication table of given number

num =int(input("Enter a number:"))
j=1
while (j<=10):
    val=num*j
    print(val, "\t")
    j+=1

print("\n---------------------------------")

#3-To check if last digit in in input number is even or odd.
number = int(input("Enter a number"))

last_digit = number%10

if(last_digit%2==0):
    print("Last digit is even")
else:
    print("Last digit is odd")

print("\n---------------------------------")   

languages = ['Java','C++']
for lang in languages:
    print(lang, end='\t')
