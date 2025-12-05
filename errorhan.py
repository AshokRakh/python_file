# import keyword
# data=keyword.kwlist
# print(data)

#SyntaxError
# amount=10000
# if amount>29000
#     print("welcome")


#TypeError
# x=90
# y="hello"
# z=x+y

#NameError
# def test():
#     print("welcome to exp")
# print(testnew())

#IndexError
# l=[1,2,3,4,5]
# print(l[8])

#KeyError   only for dictionary
# d={1:100,2:200,3:400}
# print(d[5])

#ValueError
# a="swap"
# print(float(a))

#AttributeError
# class parent:
#     def color(self):
#         print("fair")
#     def height(self):
#         print("tall")
#
# c=parent()
# c.color()
# c.height()
# c.language()

#InputoutputError/filenotfounderror
#file loacation

#ZeroDivisionError
# marks=1000
# a=marks/0
# print(a)

#Import Error
#library install nhi ki to import error

# ###How to Handle Expection
# a=10
# b=0
# c=30
# print(a/b)
# print(a/c)

# #Handing
# a=10
# b=0
# c=30
# try:
#     print(a/b)
# except:
#     print("error in a and b operation=")
# print(a/c)

#
# x=5
# y="hellow"
# try:
#     z=x+y
# except:
#     print("Error: operations on x,y,z")

#
a=[1,2,3]
try:
    print("second element",(a[1]))
    print("Fourth element",(a[3]))
except:
    print("An index error occur")

#


# try:
#     fun(3)
#     fun(5)
# except ZeroDivisionError:
#     print("ZeroDivisionError Occureed and Handled")
# except NameError:
#     print("NameError Occured")
#
#
# def fun(a):
#     if a<4:
#         b=a/(a-3)
#         print("value of b= ",b)

###Function which returns a/b
# def AbyB(a,b):
#     try:
#         c=((a+b)/(a-b))
#     except ZeroDivisionError:
#         print("a/b result in 0")
#     else:
#         print(c)
#
# #Driver program to test above function
# AbyB(2.0,3.0)
# AbyB(3.0,3.0)

###Python program to demostate finally
# try:
#     k=5/6
#     print(k)
# except ZeroDivisionError:
#     print("Can't divide by zero")
# finally:
#     print("This is always excuted")