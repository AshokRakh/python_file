# #Abstraction
# class test:
#     def price(self):
#         print(89)
#
#     def shape(self):
#         print("oval")
#
#     def model(self):
#         print("suv")
#
# t=test()
# t.model()
# t.shape()
# t.price()

#Encapsulation

class calculation:
    def add(self):
        a=10
        b=20
        c=a+b
        print(c)

    def sub(self):
        a=20
        b=20
        c=a-b
        print(c)

c=calculation()
c.add()
c.sub()

#Data Hiding
class test1:
    def__color(self):
                     print("red")

t=test1()
t.test1