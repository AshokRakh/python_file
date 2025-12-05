# #data type
# #Numeric type
# # int
# #1,12,12,23,445
# #float
# #1.2 12.13
# #complex
# import math
#
# import numpy as np
# #2+3j
#
# #sequence type
# #string
# #data='1,3,hello'
# #data.append('omkar')
# #list
# # a=[1,23,'hello']
# # #a[1]='omkar'
# # a.insert(1,12)
# # print(a.index('hello'))
# # print(a)
# #tuple
# #a=(12,23,4.4,12.22,'hello')
# #print(a[2:4])
# #set
# # a={1,2,3,4,5,6,2,3}
# # #print(a)
# # b={11,12,34,1,2}
# # c=b.difference(a)
# #
# # print(c)
# # set1 = {1, 2, 3, 4, 5}
# # set2 = {3, 4, 6, 7}
# #
# # difference_set = set1.difference(set2)
# # print(difference_set)  # Output: {1, 2, 5}
# #
# # difference_set2 = set2.difference(set1)
# # print(difference_set2)#output: {6,7}
# from numpy import random
# from scipy.special.cython_special import radian
#
# aa=random.randint(2,20,20)
# #print(aa)
# df=random.randint(50,size=(3,5))
# df=np.matrix(df)
# #print(df)
#
#
# #for loop
# '''
# aa=[12,23,12,34,56,76,5,44]
# for i in range(len(aa)):
#     if aa[i]==23:
#         print('ashok')
#
#     if aa[i]==34:
#         print('omkar')
#     else:
#         print('not a number')
#
# aa='monika']
# for i in range(len(aa)):
#     if aa[i]=='monika':
#         print('monika nighut')
#     else:
#         print('pune')
# '''
#
# #while loop
# #while condition:
# #code
# #a=a+1
# #less than >
# #ghther than <
#
# a=1
# while a<=20:
#     a+=1
#     print(a)
#     if a==10:
#        continue
#
#
#
#
#
#
#
#
#
# Accept input from the user
# first_name = input("Enter your first name: ")
# last_name = input("Enter your last name: ")
#
# # Print the names in reverse order
# print(f"Reversed name: {last_name} {first_name}")

# numbers = input("Enter a sequence : ")
#
# list = numbers.split(',')
#
# l = [int(num) for num in list]
#
# tuple = tuple(l)
# print(f"List: {l}")
# print(f"Tuple: {tuple}")

filename = input("Enter a filename: ")
file_parts = filename.split('.')
if len(file_parts) > 1:
    extension = file_parts[-1]
    print(f"The extension of the file is: .{extension}")
else:
    print("The file has no extension.")