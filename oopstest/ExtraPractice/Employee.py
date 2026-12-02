#Design an Employee class that keeps the track of how many employees are created.
#Use class variable count and provide a class method to return total employees.

class Employee:
    count=0

    #constuctor
    def __init__(self,name): #every time this gets called when object is created.
        self.name=name
        Employee.count +=1 #increment the count
        

    @classmethod
    def count_employee(cls):
       # cls.count=count
        print("Total Employees:"+str(cls.count))


emp1=Employee("Employee1")
emp2=Employee("Employee2")
emp3=Employee("Employee3")

Employee.count_employee()

print("------------------------------------------------")

#Create a Student class where
#each student gets unique auto incremented Id.Id starts from 1000.
#Use a class method to control Id generation

class Student:
    id_counter=1000

    #constructor
    def __init__(self,name):
        self.name=name
        self.id=self.increment_id()
  
    @classmethod
    def increment_id(cls): #method to increment the id
       current_id=cls.id_counter
       cls.id_counter +=1
       return current_id

    def get_details(self):
        print("Student name=",self.name+"\t id="+str(self.id))
        

stuObj1=Student("Student1")
stuObj1.get_details()

stuObj2=Student("Student2")
stuObj2.get_details()

stuObj3=Student("Student3")
stuObj3.get_details()


print("------------------------------------------------")
        
        
        
