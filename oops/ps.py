#right diagonal mattrix
a=[[1,2,3],     #left diagonal mattrix
[4,5,6],
[7,8,9]]
r=len(a)
c=len(a[0])
s=0
for i in range(r):
    for j in range(c):
        if i==j:
            print(a[i][j],end=" ")
    print()
#left diagonal mattrix  
a=[[1,2,3],     
[4,5,6],
[7,8,9]]
r=len(a)
c=len(a[0])
s=0
for i in range(r):
    for j in range(c):
        if i+j==r-1:
            print(a[i][j],end=" ")
    print()
#add the new row
b=[[1,2],
   [3,4]]
rw=len(b)
cl=len(b)
transpose=[[0]*cl for i in range(rw)]
print(transpose)
for i in range(rw):
    for j in range(cl):
        transpose[i][j]=b[i][j]
print(b)
print(transpose)
# find the syemetric matric
b=[[1,2],
   [3,4]]
rw=len(b)
cl=len(b)
transpose=[[0]*cl for i in range(rw)]
print(transpose)
for i in range(rw):
    for j in range(cl):
        transpose[i][j]=b[i][j]
print(b)
print(transpose)
if transpose!=b:
    print("not sym")
else:
    print("sym")

#add the two matrix
h=[[1,2,3],
[4,5,6],
[7,8,9]]
c=[[6,2,3],
[4,8,6],
[7,8,4]]
row=len(h)
col=len(h[0])
summax=[[0]*col for i in range(row)]
for i in range(row):
    for j in range(col):
        summax[i][j]=h[i][j]+c[i][j]
print(summax)
#sub the two matrix
h=[[1,2,3],
[4,5,6],
[7,8,9]]
c=[[6,2,3],
[4,8,6],
[7,8,4]]
row=len(h)
col=len(h[0])
summax=[[0]*col for i in range(row)]
for i in range(row):
    for j in range(col):
        summax[i][j]=h[i][j]-c[i][j]
print(summax)
#multiple the two matrix
h=[[1,2,3],
[4,5,6],
[7,8,9]]
c=[[6,2,3],
[4,8,6],
[7,8,4]]
row=len(h)
col=len(h[0])
summax=[[0]*col for i in range(row)]
for i in range(row):
    for j in range(col):
        summax[i][j]=h[i][j]*c[i][j]
print(summax)
#generate the matrix
rg=3
cg=3
matrix=[[0]*cg for i in range(rg)]
count=1
for i in range(rg):
    for j in range(cg):
        matrix[i][j]=count
        count+=1

print(matrix)