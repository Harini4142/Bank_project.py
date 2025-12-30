# #1. hellow pattren _using double loop_rect angle
# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==1 or i==n or j==1 or  j==n:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# #2. righ angle triangle_using double loop--
# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if j==1 or i==j or i==n:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# # 3.righ angle triangle_using single loop--
# n=5
# for i in range(1,n+1):
#     if i==1 or i==n:
#         print("* "*i)
#     else:
#         print("* "+"  "*(i-2)+"*")
# #4.opposite-face of triangle
# n=5
# for i in range(1,n+1):
#     print("  "*(n-i),end=" ")
#     for j in range(1,i+1):
#         if i==n or j==i or j==1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# # 5.single loop reactangle
# n=5
# for i in range(1,n+1):
#     if i==1 or i==n:
#         print("* "*(n))
#     else:
#         print("* "+"  "*(n-2)+"*")

# #6.
# n=5
# for i in range(1,n+1):
#     if i==n or i==1:
#         print("* "*(n))
#     else:
#         print("* "+"  "*(n-2)+"*")

#sorting the list:--
# sort=[2,31,5,4,8,4]
# s=len(sort)
# for i in range(s):
#     for j in range(0,s-i-1):
#         if sort[j]>sort[j+1]:
#             sort[j],sort[j+1]=sort[j+1],sort[j]
# print(sort)
import cv ,numpy as np
img=cv,imread("soil.jpg")
gray=cv.cvtcolr(img,cv.COLOR_BER2GRAY)
PRINT("WET SOIL " if NP.MEAN(GRAY)<100 else "dry soil")