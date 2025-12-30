class Gparent:
    def __init__(self,name,age):
        self.n=name
        self.a=age
        print(f"{name} is {age}")
    def details(self):
        pass
class Parent(Gparent):
    def __init__(self,name,age):
        self.n=name
        self.a=age
        print(f"{name} is {age}")
    def details(self):
        pass    
class child(Parent):
    def __init__(self,name,age):
        self.na=name
        self.ag=age
        print(f"{name} is {age}")
    def details(self):
        pass
     
child("harini",21)
Parent("mani",45)
Gparent("nani",70)

