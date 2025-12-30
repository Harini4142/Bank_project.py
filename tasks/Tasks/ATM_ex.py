class ATM:
    def __init__(self,n,ac,p,cv):
        self.name=n
        self.ac=ac
        self.__pswd=p
        self.__cvv=cv
        print(self.__pswd)
        print(self.__cvv)
    def up(self,incoming_bal):
        print("incoming_bal")    
obj=ATM("harini","1231231213",1234,456)
print(obj.name) 
print(obj.ac)
print(obj._ATM__pswd)
print(obj._ATM__cvv)
print(obj.up)

