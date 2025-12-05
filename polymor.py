#Method Overloading
#(method overloading is achieved when two/more objects/methods with same name and different arguments)
from multipledispatch import dispatch
#
# class test:
#     @dispatch(int,int)
#     def run(self,a,b):
#                      print(a,b)
#     @dispatch(int,int,int)
#     def run(self,a,b,c):
#                      print(a,b,c)
#     @dispatch(list)
#     def run(self,a):
#                     print(a)
#
# t=test()
# t.run(20,40)
# t.run(10,20,30)
# t.run(["raj"])


#Method Overriding
#(parent describe some properties but child wants to modify these properties is known as method overriding)

class parent:
    def color(self):
        print("fair")
    def height(self):
        print("Tall")

class child(parent):
    def language(self):
        print("English")
    def height(self):
        print("short")

c=child()
c.height()
c.language()
c.color()

# from multipledispatch import dispatch
# class test:
#     @dispatch(int,int)
#     def color(self,a,b):
#         print(a,b)
#     @dispatch(int,int,int)
#     def color(self,a,b,c):
#         print(a,b,c)
#     @dispatch(list)
#     def run(self,a):
#         print(a)
#
# c=test()
# c.color(40,50)
# c.color(10,20,30)
# c.run(["blue"])

# class parent:
#     def color(self):
#         print("Blue")
#     def height(self):
#         print("tall")
#
# class child(parent):
#     def language(self):
#         print("English")
#     def height(self):
#         print("short")

# c=child()
# c.language()
# c.color()
# c.height()

#class = class is a collection of object
#object= object is a instance of class.
#function= function is basically defined by parameter.