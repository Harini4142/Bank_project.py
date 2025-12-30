class Bank:
    backname="MANORANJAN BANK"
    branch="Hyderabad | Bengaluru,india"
    #create the account--
    def __init__(self,username,pan_id,address):
        self.username=username
        self.pan_id=pan_id
        self.address=address
        self.balance=0.0
        print(f'Hello {self.username} congralations! your account created successfully ')
    #deposite the amount:--
    def deposite(self,amount):
        if amount<=0:
            print("deposite amount must be greater than zero")
        else:
            self.balance=self.balance+amount
            print(f'₹{amount} deposite successfully.......')
    # withdraw the amount:---
    def withdraw(self,amount):
        if amount<=0:
            print("withdraw amount must be greater than zero.")
        elif amount>self.balance:
            print("insufficient balance")
        else:
            self.balance-=amount
            print(f'₹{amount} withdraw successfully........')
    # check the balnce:---
    def check_bal(self):
        print(f'₹{self.balance} in your account balance....')

print(f'welcome to {Bank.backname} ,{Bank.branch}')
while True:
    username=input("enter your name:").strip()
    if not username:
        print("Name cannot be empty")
    elif len(username)<2:
        print("Name must contain at least 2 characters")
    elif not username.replace(" ","").isalpha():
        print("name should contain only alphabets.")
    else:
        break
while True:
    pan_id=input("enter pan  your number:")
    if len(pan_id)==10:
        break
    print("pan number must be exactly 10 characters")
while True:
    address=input("enter your address:").strip()
    if not address:
        print("address cannot be empty.")
    elif len(address)<5:
        print("address must be at least 5 characters long.")
    else:
        break

b=Bank(username,pan_id,address)
while True:
    print('\n please select any options:')
    print('1.deposite')
    print('2.withdraw')
    print('3.check_bal')
    print("4.Exit")
    try:
        option=int(input('enter the option:-'))
    except ValueError:
        print("please enter a valid number.")
        continue
    if option==1:
        try:
            amount=float(input("enter deposted amount:"))
            b.deposite(amount)
        except ValueError:
            print("invalid amount.")
    elif option==2:
        try:
            amount=float(input("enter withdraw amount:"))
            b.withdraw(amount)
        except ValueError:
            print("Invalid amount")
    elif option==3:
        b.check_bal()
        # print(f"in your amount is ")
        
    elif option==4:
        print("thanks for using icici bank....")
        break
    else:
        print("Invalid option. choose between 1 to 4.")
        

