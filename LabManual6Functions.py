#Functions

#1.Calculate area of rectangle.
print("Enter length :")
length=int(input())

print("Enter breadth")
breadth = int(input())

def find_area_rect(n1,n2):
    area = n1*n2
    return area

#function call
area_rect = find_area_rect(length,breadth)
print("Area of Rectangle:",area_rect)
    
print("--------------------------------------------------------------------")

#2.Calculate area,diameter,circumference of circle.
print("Enter radius :")
radius=int(input())

def operations_circle(radius):
    area= 3.14 * radius * radius
    diameter = 2 * radius
    circumference = 2 * 3.14 * diameter
    return area, diameter, circumference

#function call
circle_area,circle_dia,circle_circum = operations_circle(radius)

print("Circle Operations:")
print("area : ",circle_area)
print("Diameter:",circle_dia)
print("Circumference:",circle_circum)

print("--------------------------------------------------------------------")

#3.Accept list of numbers that vary in each call as input and output a list that holds square of each element.

print("Enter number of elements to input")
number = int(input())

list_num=[]
for n in range(number):
    num = int(input("Enter element:"))
    list_num.append(num)

print("Input list:",list_num)

def find_square(list_num):
    output_list=[]
    for x in list_num:
        result = x * x
        output_list.append(result)
    print("output list:",output_list)

#function call
find_square(list_num)
        
print("--------------------------------------------------------------------")

#4.Accept a string in any charcter case and determine the number of words in given input String.

print("Enter a String to find no of words in a string:")
input_string = input()

def count_words(text):
    words=''
    words = text.strip().split()
    print('Words:',words)
    return len(words)

#function call
word_count= count_words(input_string)
print("Number of words :",word_count)

print("--------------------------------------------------------------------")

#5.Accept varying number of numerical values and return their sum and average.
#user_input = input("Enter numbers separated by spaces: ")
#numbers = [int(x) for x in user_input.split()] #unpacking
#print(numbers)     

def find_sum_avg(*x):
    sum = 0
    avg =0
    cnt=0
    for num in x:
        sum = sum +num

    count= len(x)
    avg = sum/count
    return sum,avg

#function call
sum,avg = find_sum_avg(2,3,4)
#sum,avg = find_sum_avg(numbers)
print ("Sum:",sum)
print("Average:",avg)

print("--------------------------------------------------------------------")


    
    




