import requests
print(requests)
apiurl="https://fakestoreapi.com/products"
response=requests.get(apiurl)
print(response)
class fSp:
    def __init__(self,t,i,p):
        self.title=t
        self.image=i
        self.price=p
        pass
    def pD(self):
       print(self.title)
if response.status_code==200:
    data=response.json()
    for i in data:
        title=i["title"]
        image=i["image"]
        price=i["price"]
        a=fSp(title,image,price)
        a.pD()    


