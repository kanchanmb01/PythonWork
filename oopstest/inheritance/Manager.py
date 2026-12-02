from Employee import Employee

class Manager(Employee):
    def __init__(self,name,salary,bonus):
        super().__init__(name,salary)
        self.bonus=bonus
        
    def calculate_total_sal(self):
        total_sal= self.salary + self.bonus
        print("Total Salary:"+str(total_sal))

    def display_details(self):
        super().display_details()
        print(f"bonus :{self.bonus}")


mgrObj1=Manager("Emp1",40000,5000)
mgrObj1.display_details()
mgrObj1.calculate_total_sal()

