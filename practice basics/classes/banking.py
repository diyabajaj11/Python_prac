class Account:
    def __init__(self,balance,ac_no):
        self.balance=balance
        self.ac=ac_no

    #debit method
    def debit(self,account):
        self.balance-=account
        print(account,"was debited")
        print("total balance is:",self.get_balance())
       

    #credit
    def credit(self,amount2):
        self.balance+=amount2
        print(amount2,"was credited")
        print("total balance is:",self.get_balance())
       
    def get_balance(self):
        return self.balance



acc1=Account(10000,"saving")
print(acc1.balance)
print(acc1.ac)
acc1.debit(100)
acc1.credit(200)
