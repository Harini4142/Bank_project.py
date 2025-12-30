# #sum of list using function and statements:
# a=[1,2,3,4,5,6]
# length=len(a)
# index=0
# sum=0
# def sum_of_list(a,length,sum,index):
#     if index==length:
#         return sum
#     return sum_of_list(a,length,sum+a[index],index+1)
# print(sum_of_list(a,length,sum,index))
# #sum of febinoci--
# def fib(n):
#     if n==0 or n==1:
#         return n
#     return fib(n-1)+fib(n-2)
# def fib_series(sum,n,i,l):
#     if i==n:
#         return sum,l
#     l.append(fib(i))
#     return fib_series(sum+fib(i),n,i+1,l)
# n=7
# sum=0
# i=0
# l=[]
# print(*fib_series(sum,n,i,l))
# # #sorting the list
# # a=[1,5,2,8,3]
# # for i in range(1,len(a)):
# #     key=a[i]
# #     j=i-1
# #     while j>=0 and a[j]>key:
# #         a[j+1]=a[j]
# #         j-=1
# #         a[j+1]=key
# # print(a)
# # b=[4,7,2,4,9,27]
# # d={}
# # for i in b:
# #     if i in d:
# #         d[i]+=1
# #     else:
# #         d[i]=1
# #     for j in d.items():
# #         if j==1:
# #             print(i)
# #             break