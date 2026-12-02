from Employee import Employee
class SalesPerson(Employee):
    def __init__(self, salary):
        super().__init__(salary)

    def calculate_salary(self):
        commission=500
        total_sal=super().calculate_salary()+commission
        #print(f"total salary for SalesPerson : {total_sal}")
        return total_sal
