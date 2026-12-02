class Student:
    name=None
    rollNo=None
    percentage=None

    def set_details(self,name,rollNo,percentage):
        self.name=name
        self.rollNo=rollNo
        self.percentage=percentage
        
    
    def print_details(self):
        print("Name:",self.name,"\t Roll No:",self.rollNo,"\t Percentage:",self.percentage)


    #Using setter & getter methods for each data members
    def set_name(self,name):
        self.name=name

    def get_name(self):
        print("Name :",self.name)

    def set_rollNo(self,rollNo):
        self.rollNo=rollNo

    def get_rollNo(self):
        print("RollNo:",self.rollNo)

    def set_percentage(self,percentage):
        self.percentage=percentage

    def get_percentage(self):
        print("Percentage:",self.percentage)


student1= Student()

#Using set and print methods
n1,r1,p1="Student1",11,98.5
student1.set_details(n1,r1,p1);
student1.print_details()

student2=Student()

#Using setter & getter methods
student2.set_name("Student2")
student2.set_rollNo(22)
student2.set_percentage(95.6)

student2.get_name()
student2.get_rollNo()
student2.get_percentage()

        
