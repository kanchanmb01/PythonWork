class Department:
    def __init__(self,dept_code,dept_name):
        self.dept_code=dept_code
        self.dept_name=dept_name

    def get_dept_details(self):
        return f"Dept code:, {self.dept_code}, Dept name:{self.dept_name}"