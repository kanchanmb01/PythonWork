#2 - Area of right angled triangle
base=10
height=5

print(f'Base-{base} Height-{height}, Area of Right angled triangle-{0.5 * base * height}')

area= 0.5 * base * height
#result = "Area of %d and %d right angled triangle="%(base,height,area)
#print(result)

#3-Calculate salary details
salary=50000
da=0.05 * salary
hra =0.03 * salary
pf=750
it=2000
gross= salary + hra + da
net_salary = gross-pf-it

empName = "Employee Name = ABC"
empDesig = "Employee Designation = Team Leader"
empDept  = "Department = Development"
print(empName,empDesig,empDept,sep='\n')
print("DA="+ str(da),sep='\n')
print("HRA="+ str(hra),sep='\n')

#4 - Circle calculations
val = input("Enter radius of the circle")
radius = float(val)

diameter = (2*radius)
print(" Circle diameter : ",diameter)

area= 2 * 3.14 * (radius ** 2)
print(" Circle area : ",area)

circumference = 3.14 * diameter
print(" Circle circumference : ",circumference)

#5-Input student details, do the calculations and display
fname= input("Enter Student Full Name")
#print(fname)

val = input("Enter Maths marks")
maths = float(val)

val = input("Enter English marks")
english = float(val)

val = input("Enter Science marks")
science = float(val)

total = maths + english + science
avg = total/3
print("-----------------------------------")
print(f"Student Name-{fname}")
print("-----------------------------------")
print(f"Marks Maths-{maths} English-{english} Science-{science}")
print("-----------------------------------")
#print(f"Total-{total} Average-{ %0.2f avg}")
print("-----------------------------------")
