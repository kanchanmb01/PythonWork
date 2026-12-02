#Create a class Student with attributes name and marks.
#Overload the > operator to compare marks of two students.
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    def __gt__(self,other):
        return self.marks > other.marks
    
student1=Student("Sarita",78)
student2=Student("Radha",98)

print(student1>student2) #False
print(student2>student1) #True