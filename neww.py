'''
class Student :
    def _init_(self,n,a): #constructor
        self.name = n       #data     public
        self.age = a        #data    public
        self.__college = "PCCOE"    #data private

    def printdetails(self):
        print("name is",self.name,"age is",self.age)

    def printsecret(self):                    #public method
        print("college is",self.__college)    #private data
        self.__privatefun()                   #calling private method inside call

    def __privatefun(self):                    #private method
        print("something")

obj = Student("rohit",20)
obj.printdetails()

obj2 = Student("sahil",25)
obj2.printdetails()

obj2.name="Harish"
obj2.age = 30
obj2.printdetails()

print(obj2.name)
print(obj2.age)
obj2.printsecret()


#Create a class Rectangle that calculates area and perimeter.

'''


# class Rectangl:
#     def __init__(self, l, w):
#         self.length = l
#         self.width = w
#
#     def area(self):
#         aa = self.length * self.width
#         print(aa)
#     def perimeter(self):
#         az=2*(self.length + self.width)
#         print(az)
#
# obj = Rectangl(10, 20)
# obj.area()
#
# obj1 = Rectangl(10, 20)
# obj1.perimeter()

# import math
# # Create a class circle that calculates area and perimeter
# class circle:
#     def _init_(self,r):
#         self.radius=r
#
#     def area(self):
#         self.area= math.pi*(self.radius*self.radius)
#         print(round(self.area,2))
#
#     def perimeter(self):
#         self.perimeter=math.pi*2*self.radius
#         print(round(self.perimeter,2))
#
# c=circle(10)
# c.area()
# c.perimeter()

#Create a class Book with title and author. Display details using a method.
# class Book:
#     def _init_(self,T,A):
#         self.title=T
#         self.Author=A
#
#     def info(self):
#         print("Book",self.title,'has author name',self.Author )
#
# B=Book("\'Paradise Lost\'","\'Milton and john\'.")
# B.info()

# Create a class Employee with name and salary. Show employee info.
# class employees:
#     def _init_(self,name,salary):
#         self.name=name
#         self.salary=salary
#
#     def info(self):
#         print(self.name ,"has",self.salary)
# e=employees("ashok",50000)
# e.info()

#Create a calculator program that gives sum difference product and division

# class calculatar:
#     def __init__(self,a,b):
#
#         self.a=a
#         self.b=b
#
#     def sum(self):
#         print(self.a+self.b)
#
#     def diff(self):
#         print(self.a-self.b )
#
#     def product(self):
#         print(self.a*self.b)
#
#     def division(self):
#         print(self.a/self.b)
#
# c=calculatar(100,12)
# c.sum()
# c.diff()
# c.product()
# c.division()

class Bank:                                     #abstraction
    def __init__(self,balance):
        self.balance=balance

    def credit(self,balance):
        self.balance = self.balance +balance

    def debit(self,balance):
        self.__debitamount(balance)

    def __debitamount(self,balance):                #private method
        if(balance <= self.balance):
            self.balance = self.balance - balance
        else:
            print("insufficient funds")

    def getbalance(self):
        print("the account balance is",self.balance)

c = Bank(10000)
c.getbalance()

c.credit(5000)
c.getbalance()

c.debit(17000)
c.getbalance()

c.debit(13000)
c.getbalance()


class PrintSomething:                                     #encapsulation

    def fruits(self):
        print("I like orange")

    def veges(self):
        print("I like brinjal")

c = PrintSomething()
c.fruits()
c.veges()


class Parent :               #parent class                # Single Inheritance
    def height(self):
        print("I am tall")

class Child(Parent) :       #child class
    def haircolor(self):
        print("hair color is blonde")

x = Child()
x.height()
x.haircolor()



class Father :               #parent class                # Multiple Inheritance
    def height(self):
        print("I am tall")

class Mother :                 #parent class
    def skincolor(self):
        print("Skin color is fair")

class Son(Father,Mother) :       #child class
    def haircolor(self):
        print("hair color is blonde")

x = Son()
x.height()
x.skincolor()
x.haircolor()



class Grandfather :               #parent class    # Multi level inheritance
    def height(self):
        print("I am tall")

class Father(Grandfather) :                 #parent class
    def skintype(self):
        print("I am skinny")

class Son(Father) :       #child class
    def haircolor(self):
        print("hair color is blonde")

x = Son()
x.height()
x.skintype()
x.haircolor()


class MethodOverLoading :   #method overloading

    def hello(self, a=None):
        if a is None :
            print("this has no param")
        else :
            print("value is somethng",a)

c = MethodOverLoading()
c.hello()
c.hello("banana")


class Parent():                         #method overriding
    def height(self):
        print(" I am tall")

class Child(Parent):
    name = ""
    def height(self):
        print("I am short")

c = Child()
c.height()




























