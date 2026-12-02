#Derived class of BankAccount
from BankAccount import BankAccount
class SavingAccount(BankAccount):
    def __init__(self, balance):
        super().__init__(balance)

    def calculate_interest(self):
        rate=0.05
        interest=self.balance*rate
        print(f"Saving account interest calculated:{interest:.2f}")
        return interest
    
general_acc=BankAccount(5000)
general_acc.calculate_interest() #Base class method used

saving_acc=SavingAccount(5000)
saving_acc.calculate_interest() # Derived class i.e SavingAccount class method