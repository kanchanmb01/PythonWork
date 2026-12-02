from Department import Department
from Project import Project

class Employee(Department,Project):
    def __init__(self,dept_code,dept_name,project_name,client_name,project_manager,emp_name,emp_desig):
        Department.__init__(self,dept_code,dept_name)
        Project.__init__(self,project_name,client_name,project_manager)
        #instance variables of Child class i.e Employee class
        self.emp_name=emp_name
        self.emp_desig=emp_desig

    def get_emp_details(self):
        dept_details=self.get_dept_details()
        project_details=self.get_project_details()
        return f"For {self.emp_name} with designation as {self.emp_desig} has "+ dept_details + project_details


emp=Employee("101","Global Delivery dept","Account Project","client xyz","pyq manager","employee1","software engineer")
print(emp.get_emp_details())
print("from child class :",emp.get_dept_details())
print("from child class project manager details:",emp.project_manager)