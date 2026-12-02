class Employee:
     def __init__(self,salary):
         self.salary=salary

     def calculate_salary(self):
        hra=100
        da=200
        pf=300
        total_sal=self.salary+hra+da-pf
        #print(f"total salary for employee : {total_sal}")
        return total_sal
