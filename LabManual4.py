#e-To check if given word is present in input string.

inputString = input("Enter input string")
word = input("Enter word")
present = inputString.find(word)
if present>-1:
    print(word + " is present in entered string " + inputString)
else:
    print("Entered word not found")

print("-----------------------------------")

#d- Convert input string in capital letters or vice versa

#convert to upper case
string1 = input("Enter input string to convert into upper case")

if(string1.isupper() == False):
    string1 = string1.upper()
    
print(string1)

print("-----------------------------------")
    
#convert to lower case
string2 = input("Enter input string to convert into lower case")

if(string2.islower() == False):
    string2 = string2.lower()
    
print(string2)

print("-----------------------------------")

#c- Count number of words in given string.

text = "Hello world, this is Python"
word_count = len(text.split())
print(word_count)

print("-----------------------------------")

#b-calculate length of input string without using built in fucntion.
inputStr = input("Enter input string")
print(len(inputStr))

print("-----------------------------------")

#a - count number of non vowel characters in a string.
inString = input("Enter a string to count non vowel char:")
count=0
for char in inString:
    if(char == 'a' or char=='A' or char == 'e' or
       char== 'E' or char == 'i' or char == 'I' or
       char== 'o' or char == 'O' or char== 'u' or char == 'U'):
        continue
    else:
        count+=1

print(count)
    
print("-----------------------------------")

#Some more problems related to String
#Write a program to count how many times a specific character appears in a string
inputText1 = input("Enter a String :")
inputChar = input("Enter Char")

print('Char appeared in string :',str(inputText1.count(inputChar)))

print("-----------------------------------")

#Write a program to count the number of vowels and consonants in a string.             

text = "Testing for consonants and vowels"
print(text.isalpha())

print("-----------------------------------")

#Write a program to find the length of a string without using the len() function.
text2 = input("Enter input string")
count=0
for i in text2:
    count+=1
print("length if input string: "+str(count))

print("-----------------------------------")

#Write a program to print each character of a string on a new line.
text2 = input("Enter input string")
for i in text2:
    if(i.isspace()):
       continue
    print(str(i) + "\n")
    
print("-----------------------------------")

#Write a program to reverse a given string.

text3 = input("Enter input string")

print("Reversed string : ")
print(text3[::-1])

print("-----------------------------------")

#Write a program to check whether a string is a palindrome or not.

inString = input("Enter input string")
revString = inString[::-1]

if(inString == revString):
    print("Entered String is Palindrome")
else:
    print("Entered String is NOT Palindrome")

print("-----------------------------------")

#Write a program to count the number of spaces in a string.

text4 = input("Enter input string")
cnt=0
for i in text4:
    if(i.isspace()):
       cnt+=1
print(cnt)

print("-----------------------------------")

#Write a program to remove all spaces from a string.

text5 = input("Enter input string")
text5=text5.replace(" ","")
print(text5)


print("-----------------------------------")

#Write a program to print the first and last character of a string.

text5 = input("Enter input string")
first_char= text5[0]
last_char = text5[-1]

print("first char ", first_char,"Last char :",last_char)


print("-----------------------------------")

#Calculatr and display consonanat and vowel in a string.
inString = input("Enter a string to count vowel/consonant char:")
vowel=0
consonant=0
for char in inString:
    if(char == 'a' or char=='A' or char == 'e' or
       char== 'E' or char == 'i' or char == 'I' or
       char== 'o' or char == 'O' or char== 'u' or char == 'U'):
        vowel+=1
    else:
        consonant+=1

print("consonant:",consonant , "\t","Vowel:",vowel)


print("-----------------------------------")

#Write a Python program to check whether the given string contains only alphabets.

name = input("Enter a string")
if name.isalpha():
    print("Given string contains ONLY aplhabets");
else:
    print("Given string contains other than aplhabets");
    
print("-----------------------------------")

#To count how many words in a sentence contain only alphabets.

#senetence = "Hello world, this is Python"
senetence = input("Enter a string")
cnt=0;
words = senetence.split(' ')
for word in words:
    print(word)
    if word.isalpha():
        cnt+=1
print('words containing alphabets ONLY: ' + str(cnt))

print("-----------------------------------")

#To remove all non-alphabetic characters from a string.


#To check whether a string contains only numeric characters.
name = input("Enter a string")
if name.isnumeric():
    print("Given string contains ONLY numeric values");
else:
    print("Given string contains other than numeric values");
    
print("-----------------------------------")

#program that counts the number of numeric characters in a string.

senetence = input("Enter a string")
cnt=0;
numbers = senetence.split()
for number in numbers:
    print(number)
    if number.isnumeric():
        cnt+=1
print('Numeric chars: ' + str(cnt))

print("-----------------------------------")


#to extract all numeric characters from a string.

senetence = input("Enter a string")
numbers = senetence.split()
for number in numbers:
    if number.isnumeric():
        print(number)


print("-----------------------------------")

#to pad a number with zeros to make it a 6-digit number.
numberString = input("Enter a number")
print(numberString.zfill(6))

print("-----------------------------------")

#a program that converts student roll numbers into 4-digit format using zfill()
rollNo= input("Enter Student roll no")
print(rollNo.zfill(4))

print("-----------------------------------")

#a program to split a sentence into words and print each word on a new line.

senetence = input("Enter a string")
cnt=0;
words = senetence.split(' ')
for word in words:
    print(word)

print("-----------------------------------")
#a program to count the number of words in a sentence using split()

senetence = input("Enter a string")
cnt=0;
words = senetence.split(' ')
for word in words:
    cnt+=1
print('Number of words: ' + str(cnt))

print("-----------------------------------")
