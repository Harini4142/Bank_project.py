import requests
apiurl="https://jsonplaceholder.typicode.com/posts"
res=requests.get(apiurl)
print(res,"res")

