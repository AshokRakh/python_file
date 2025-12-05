# import keyword
# data=keyword.kwlist
# print(data)

#1..SyntaxError
# amount=10000
# if amount>2999
#     print("You are not eligible to purchase dsa self paced")
#
#2..TypeError
# x=5
# y="hellow"
# z=x+y


#3..Index Error
# l=[1,2,3,4,5]
# print(l[7])

#4..Name Error
# def test():
#     print("Welcome to exp")
# print(testnew())

#5...Key Error
# d={1:100,2:200,3:400}
# print(d[8])

#6..Value Error
# a="swap"
# print(float(a))

#7..AttributeError
# class parent:
#     def colour(self):
#         def height(self):
#             print("fair")
#         def height(self):
#             print("tall")
#
# c=parent()
# c.colour()
# c.height()
# c.language()

#8..IOError
# import pandas as pd
# data=pandas.write_csv(r"c:\users\admin\Desk\exceptions.txt")
# data=pandas.read_csv(r"C:\Users\admin\Desk\exceptions.txt")

#9..Zerodivisionerror

# marks=10000
# a=marks/0
# print(a)

#10...Import Error

#How to handle exception
# x=5
# y="hello"
# try:
#     z=x+y
# except TypeError:
#     print("Error: operation on x,y,z")
#
#2
# a=[1,2,3]
# try:
#     print("Second element",(a[1]))
#     print("Fourth element",(a[3]))
# except:
#     print("An Index error occured")

#3
# def fun(a):
#     if a<4:
#         b=a/(a-3)
#         print("Value of b=",b)
#
# try:
#     fun(2)
#     fun(3)
# except ZeroDivisionError:
#     print("ZeroDivisionError occured and Handled")
# except NameError:
#     print("NameError Occurred")

#4...Function which returns a/b
def AbyB(a,b):
    try:
        c=((a+b)/(a-b))
    except ZeroDivisionError:
        print("a/b result in 0")
    else:
        print(c)

AbyB(2.0,3.0)
AbyB(3.0,3.0)

