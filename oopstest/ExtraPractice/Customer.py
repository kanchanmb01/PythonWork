class Customer:
    id=None
    name=None
    age=None
    email=None

    #setter and getter methods for data members
    def set_id(self,id):
        self.id=id

    def get_id(self):
        print("Customer id=",self.id)
        return self.id

    def set_name(self,name):
        self.name=name

    def get_name(self):
        print("Customer name'",self.name)
        return self.name

    def set_age(self,age):
        self.age=age

    def get_age(self):
        print("Customer age", self.age)
        return self.age

    def set_email(self,email):
        self.email=email

    def get_email(self):
        print("Customer email=",self.email)
        return self.email


    #Customer class constructor
    def __init__(self,id,name,age,email):
        self.id=id
        self.name=name
        self.age=age
        self.email=email

    #Using set details method
    def set_customer_details(self,id,name,age,email):
        self.id=id
        self.name=name
        self.age=age
        self.email=email

    
    def print_customer_details(self):
        print("Customer details--")
        print("id=",self.id,"\t name=",self.name,"\t age=",self.age,"\t email=",self.email)
        

#Creating object for Customer with constructor
customer1=Customer(101,"Customer1",24,"customer1@gmail.com")

#using getter methods
customer1.get_id()
customer1.get_name()
customer1.get_age()
customer1.get_email()

print("\n After modification1")

#using setter methods
customer1.set_email("customer1_modifed@gmail.com")
customer1.set_age(30)

customer1.get_id()
customer1.get_name()
customer1.get_age()
customer1.get_email()

print("\n After modification2")

#using set and print customer details methods
customer1.set_customer_details(customer1.get_id(),customer1.get_name(),35,"cust_againmodified@gmail.com")
customer1.print_customer_details()

    
        
