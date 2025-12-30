# # count the alphabets:--
# s="aaabbaabbbc"
# res=s[0]
# c=1
# for i in range(1,len(s)):
#     if s[i]==s[i-1]:
#         c+=1
#     else:
#         res+=str(c)+s[i]
#         c=1
# res+=str(c)
# print(res)  
# # find the second largest number using functions----
# def second_max(nums):
#     length=nums[0]
#     for i in nums:
#         if i>length:
#             length=i
#     s_len=nums[0]
#     for j in nums:
#         if j>s_len and j!=length:
#             s_len=j
#     return  s_len
# #insertion sort--
# a = [3,5,8,1,2]
# for i in range(1, len(a)):
#     key = a[i]
#     j = i - 1
#     while j >= 0 and a[j] > key:
#         a[j + 1] = a[j]
#         j -= 1
#     a[j + 1] = key
# print("Sorted array:", a)
# # #count the 0's and 1's
# # a="0001110010111"
# # resl=a[0]
# # s=1
# # for i in range(1,len(a)):
# #     if a[i]==a[i-1]:
# #         s+=1
# #     else:
# #         resl+=str(s)+a[i]
# #         s=1
# # resl+=str(s)
# # print(resl)
