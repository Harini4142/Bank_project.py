import requests
print(requests)
apiurl="https://fakestoreapi.com/products"
res=requests.get(apiurl)
print(res,"res")

if res.status_code==200:
    c=res.text
   # print(c)
    #print(type(c))
    for i in c:
        if i["category"]=="electronics":
            print(i)
    
