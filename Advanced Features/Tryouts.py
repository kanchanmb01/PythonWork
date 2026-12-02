import re

result = re.match("hello","hello world")
print(result) #<re.Match object; span=(0, 5), match='hello'>

result = re.findall(r"\d","This is the 12th player.") # find for digits
print(result) #['1', '2']

result=re.findall(r"\w+","Hello World!") #alphanumeric chars-alphanets,digits,_
print(result) #['Hello', 'World']
#for only w - ['H', 'e', 'l', 'l', 'o', 'W', 'o', 'r', 'l', 'd']

result=re.findall(r"\s","Hello world!")
print(result) #[' ']

result=re.findall(r"[aeiou]","Regular expressions are cool!")
print(result)
# [aeiou] - ['e', 'u', 'a', 'e', 'e', 'i', 'o', 'a', 'e', 'o', 'o']
# [^aeiou] - ['R', 'g', 'l', 'r', ' ', 'x', 'p', 'r', 's', 's', 'n', 's', ' ', 'r', ' ', 'c', 'l', '!']

result=re.findall(r"\d+","My phone number is 123456.")
print(result) #['123456']

result=re.match(r"^a...s$","abyss")
print(result) #<re.Match object; span=(0, 5), match='abyss'>

result=re.split(r"\d+","Twelve:12 EnghtyNone:89.") #split by digit here
print(result)

#to check----answer incorrect
pattern='^a...d$'
text='apple'
#result=re.match(r"^a...d$","able")
result=re.match(pattern,text)
#print(result)
if result:
    print("search successful")
else:
    print("Search not found")

result=re.findall(r"\d+","Welcome 2026, we are here.By 2025")
print(result)

result=re.findall(r"\d","Emma has saved 50000 at the age 35.")
print(result)
#'\\d'[]
#'\d' ['5', '0', '0', '0', '0', '3', '5']
#'\d+' ['50000', '35']

string="""Python \t is \t dynamically \n typed \t language"""
print(string)
#o/p-Python   is      dynamically
# typed   language

pattern="\s+"
replace=''
new_string=re.sub(pattern,replace,string)
print(new_string) # Pythonisdynamicallytypedlanguage

result=re.search("\APython","Python is versatile language")
print(result)
if result:
    print("pattern matched and exist with in string")
else:
    print("match not found")

#To check for begining of string    
result=re.match(r"\AHello","Hello world!")
print(result) #<re.Match object; span=(0, 5), match='Hello'>

#To check for begining of string
result=re.search(r"Hello\Z","world Hello")
print(result) 

result=re.search(r"world","Hello world!")
print(result) #<re.Match object; span=(6, 11), match='world'>
print(result.group()) #world

org_text="There are 12 apples and 34 oranges"
new_text=re.sub(r"\d+","xxx",org_text)
print(new_text)
#\d+- There are xxx apples and xxx oranges
#\d - There are xxxxxx apples and xxxxxx oranges

result=re.split(r"\s+","Split this sentence into words")
print(result) #['Split', 'this', 'sentence', 'into', 'words']

print("---------------------------------------------------------------------------")

#List comprehension
matrix=[[1,2,3],[4,5,6],[7,8,9]]
transposed=[[row[i] for row in matrix] for i in range(3)]
print(transposed)

print("---------------------------------------------------------------------------")

s1="Python is super fantastic!"
s2="Python is superb"
p1=r"super$"
p2=r"superb$"
match=re.search(p1,s1)
if match:
    print("match found")
else:
    print("match not found")

print("---------------------------------------------------------------------------")