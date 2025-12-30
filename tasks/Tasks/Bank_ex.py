class Bank_Example:
    def __init__(self,n,bal,acc,p):
        self.name=n
        self.balance=bal
        self.account_n=acc
        self.ps=p
    def show_details(self):
        print(f"{self.name} with balance{self.balance}")  
    def deposite(self,d_num,d_amount):
        if self.account_n==d_num:
            if self.balance>0:
                self.balance+=d_amount
                print(f"total amount is{self.balance} after deposite",d_amount)
        else:
                print("pls enter crt acc_num")              
    def withdraw(self,w_amount,w_p):
        if self.ps==w_p:
            if w_amount<=self.balance:
                self.balance-=w_amount
                print(f"{w_amount} is drawn successfully")
                print(f"after withdraw balance {self.balance} min_balace")
        else:
            print("incorrect the pin")    
    def check_bal(self,pin):
        if self.ps==pin:
            print(f"{self.balance} is currently bal")
        else:
            print("pls enter crt pin")    
obj=Bank_Example("harini",30000,"123123123123",456)   
obj.show_details() 
obj.deposite("123123123123",20000)
obj.withdraw(10000,456)
obj.check_bal(456)

