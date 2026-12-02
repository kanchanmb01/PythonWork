from Employee import Employee
from SalesPerson import SalesPerson

class Manager(Employee):
    def __init__(self, salary):
        super().__init__(salary)

    def calculate_salary(self):
        incentive=1000
        total_sal=super().calculate_salary()+incentive
       # print(f"total salary for Manager : {total_sal}")
        return total_sal
        

manager=Manager(5000)
print(manager.calculate_salary())

salesPerson=SalesPerson(5000)
print(salesPerson.calculate_salary())

emp=Employee(5000)
print(emp.calculate_salary())