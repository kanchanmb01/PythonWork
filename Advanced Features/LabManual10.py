import re

pattern=re.compile("python")
count=0
matcher=pattern.finditer("learning python is very easy python")
for match in matcher:
    print("Match is available at start index:",match.start())
    count+=1
print("Number of occurrences:",count)

print("------------------------------------------------------------")

#To check entered string contains only alphabets or alphanumeric chars
text=input("Enter text:")
pattern=r"[a-zA-Z]+"
result=re.fullmatch(pattern,text)
if result:
    print("It contains only aplhabets(capital or small)")
else:
    print("It contains alphanumeric chars as well")


print("---------------------------------------------------------------")
#To find all words starting with letter 'a'

pattern = r"\b[aA]\w+" 
text="Apple is a fruit and apricot is another one and alomond is dry fruit."
matches=re.findall(pattern,text)
print(matches)

print("---------------------------------------------------------------")

import re

pattern = r"a{2,3}"
text = "daat"

print('test-----------',re.search(pattern, text))

print("---------------------------------------------------------------")

#Extract all positive elements from list using list comprehension technique.
listnums=[12,-4,75,-35,-92,121,500,-235]
positive_num=[num for num in listnums if num>=0]
print(positive_num)

print("---------------------------------------------------------------")

#Obtain a list containing only scripting language.
languages=['javascript','typescript','python','golang','vbscript']
script_lang=[lang for lang in languages if(re.search(r"script$",lang))]
print(script_lang)

print("---------------------------------------------------------------")

#find the square of each element in list.
numlist=[3,5,7,4,11,8]
square_num_list=[num*num for num in numlist]
print(square_num_list)

print("---------------------------------------------------------------")
#find all names that start with letter 'R'
names=["Arnavi","Raghav","Vrushabh","Rudransh","Reeva","Emma","Maira"]
new_names=[name for name in names if(re.match(r"\AR",name))]
print(new_names)

print("---------------------------------------------------------------")

#Create @capitalcase_decorator when applied to any function converts the string parameter
#of target function to upper case letter.

def capitalcase_decorator(func):
    def wrapper(word):
        print("entered word:",word)
        return func(word.upper())     
    return wrapper

@capitalcase_decorator
def convert_to_upper(word):
    return f"Upper cased word {word}"

print(convert_to_upper("apple"))

print("---------------------------------------------------------------")