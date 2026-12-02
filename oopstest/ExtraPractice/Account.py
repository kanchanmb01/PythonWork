class Account:
    accno=None
    ownername=None
    balance=None

    def __init__(self):
        self.accno=101
        self.ownername="Owner1"
        self.balance=5000

    def __init__(self,accno,owner,balance):
        self.accno=accno
        self.ownername=owner
        self.balance=balance

    def set_accno(self,accno):
        self.accno=accno

    def set_owner(self,owner):
        self.ownername=owner

    def set_balance(self,balance):
        self.balance=balance

    def get_accno(self):
        return self.accno

    def get_owner(self):
        return self.ownername

    def get_balance(self):
        return self.balance

    def print_account_details(self):
        print("Account details--")
        print("Acc no=",self.accno,"\t Owner=",self.ownername,"\t Balance=",self.balance)

#Using Parametric Constructor with print method
account1=Account(101,'Owner1',5000)
account1.print_account_details()

#Using Parametric Constructor with getter/setter methods
account2=Account(202,'Owner2',10000)
print("\n Account details with Get methods")
print("Acc no=",account2.get_accno(),"\t Owner=",account2.get_owner(),"\t Balance=",account2.get_balance())
    
    
