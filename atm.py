class SBI_bank:
    def __init__(self, name, min_bal, ac_num, pin_num):
        self.user_name = name
        self.min_bal = min_bal
        self._ac_num = ac_num
        self._pin_num = pin_num

    def show_details(self):
        print(f"{self.user_name} has minimum balance ₹{self.min_bal}")

    def deposit_amount(self, d_ac_num, d_amount):
        if self._ac_num == d_ac_num:
            if d_amount > 0:
                self.min_bal += d_amount
                print(f"Deposited ₹{d_amount}. Total balance: ₹{self.min_bal}")
            else:
                print("Deposit amount must be greater than 0")
        else:
            print("Incorrect account number:", d_ac_num)

    def withdraw_amount(self, w_amount, w_pin):
        if self._pin_num == w_pin:
            if w_amount <= self.min_bal:
                self.min_bal -= w_amount
                print(f"₹{w_amount} withdrawn successfully")
                print(f"Remaining balance: ₹{self.min_bal}")
            else:
                print("Insufficient balance")
        else:
            print("Incorrect PIN")

    def check_bal(self, c_pin):
        if c_pin == self._pin_num:
            print(f"Current balance: ₹{self.min_bal}")
        else:
            print("Please enter correct PIN")


# Create an object and test
sbi = SBI_bank("Harini", 10000, "123123123123", 1234)

sbi.show_details()
sbi.deposit_amount("123123123123", 5000)
sbi.withdraw_amount(2000, 1234)
sbi.check_bal(1234)
