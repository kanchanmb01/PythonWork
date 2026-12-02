#Base class
class BankAccount:
    def __init__(self,balance):
        self.balance=balance

    def calculate_interest(self):
        rate=0.2 #2% interest rate
        interest = self.balance*rate
        print(f"Base interest calculated:{interest:.2f}")
        return interest
        