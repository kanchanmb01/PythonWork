#Write a Python program to count the frequency of each element in the list using a dictionary.-----DONE
nums = [2, 3, 2, 5, 3, 2, 7]
nums_freq={}

for i in nums:
    if i in nums_freq:
        nums_freq[i] +=1
    else:
        nums_freq[i] =1
print('Number frequencies',nums_freq)

#o/p - > {2: 3, 3: 2, 5: 1, 7: 1}

print("--------------------------------------------------------------------------------------------------------")

#A dictionary stores student names and their marks.-----DONE
marks = {"Ram": 78, "Shyam": 65, "Amit": 90, "Neha": 55}

total_marks=0
values_list=[]
for value in marks.values():
    values_list.append(value)
    total_marks=total_marks+value

#print('values--------------',values_list)

#Find the student with highest marks
max_value=max(values_list)

for key,value in marks.items():
    if value == max_value:
        sname=key
        
print('student with highest mark is:',sname,max(marks.values()))

#Find the student with lowest marks
min_value=min(values_list)
for key,value in marks.items():
    if value == min_value:
        sname=key
        
print('student with Lowest marks is:',sname,min(marks.values()))

#Calculate average marks

numberOfStud=len(values_list)
average_marks=total_marks/numberOfStud

print('Average marks:',average_marks)


print("--------------------------------------------------------------------------------------------------------")

#Write a program to count the frequency of each character in a string using a dictionary.----DONE

def char_frequency(s):
    freq = {}  # empty dictionary
    for char in s:
        if char in freq:
            freq[char] += 1  # increment count if char already exists
        else:
            freq[char] = 1   # initialize count if char is new
    return freq

text = "banana"
result = char_frequency(text)

print("Character frequencies:",result)
            
#o/p -> {'b':1,'a':3,'n':2}
    
print("--------------------------------------------------------------------------------------------------------")

#Create a dictionary where:----------DONE
#key "even" stores all even numbers
#key "odd" stores all odd numbers

nums = [10, 15, 8, 7, 20]

even_list=[]
odd_list=[]

for i in nums:
    if(i%2 == 0):
        even_list.append(i)
    else:
        odd_list.append(i)

print(even_list)
print(odd_list)
    
nums_dict = dict({'even':even_list,'odd':odd_list})
print(nums_dict)

#o/p -> {'even':[10,8,20], 'odd':[15,7]}

print("--------------------------------------------------------------------------------------------------------")

#Write a program to swap keys and values of a dictionary.----DONE

d = {"a":1, "b":2, "c":3}
swapped={}

for key,value in d.items():
    swapped[value]=key

print('original:',d)
print('Swapped:',swapped)

#o/p - > {1:'a', 2:'b', 3:'c'}

print("--------------------------------------------------------------------------------------------------------")

#Write a program to find keys that have the same value.-------DONE

d = {"a":10, "b":20, "c":10, "d":30, "e":20}

value_map={}
for key,value in d.items():
    value_map.setdefault(value,[]).append(key)

print('keys having same values:',value_map)

#o/p  ->  {10: ['a', 'c'], 20: ['b', 'e'], 30: ['d']}

print("--------------------------------------------------------------------------------------------------------")



