class Banking:
    def __init__(self,acc_no, ac_pass):
        self.acc_no=acc_no
        self.__ac_pass=ac_pass
    
    def reset_pass(self):
        print(self.__ac_pass)

ac1=Banking(1234,"abcd")
print(ac1.reset_pass())
