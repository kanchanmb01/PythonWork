class BankAccount:
    interest_rate=7.2
    acct_id=None
    acct_name=None

    #constructor
    def __init__(self,acct_id,name):
        self.acct_id=acct_id
        self.acct_name=name

    @classmethod
    def update_interest_rate(cls,intRate):
        cls.interest_rate=intRate

    #instance method
    def get_details(self):
        #res="Acct Id="+self.acct_id+"\tName=" + self.acct_name+"\tInterest Rate="+self.interest_rate
       # return res
       print("Acct Id="+str(self.acct_id)+"\t Name=" + self.acct_name+"\t Interest Rate="+str(self.interest_rate))

#Created object for class
acct1=BankAccount(101,"Account1")
acct1.get_details()

acct2=BankAccount(102,"Account2")
acct2.get_details()

#Updated interest rate at class level(using class method as interest rate is class variable)which is applied to all accounts.
BankAccount.update_interest_rate(8.5)

acct1=BankAccount(101,"Account1")
acct1.get_details()

acct2=BankAccount(102,"Account2")
acct2.get_details()
        
        
    
