class Employee:
    empid=None
    name=None

    def set_values(self):
        self.empid=100
        self.name='Emp1'

    def show(self):
        print(self.empid,self.name)


e1=Employee()
e1.set_values()
e1.show()

print(e1.name,e1.empid)
