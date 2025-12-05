# class parent:
#     def height(self,a,b):
#         print("a=",a,"b=",b)
#
# c=parent()
# c.height(10,20)
#
# #Add
# class add:
#     def addition(self,a,b):
#         c=a+b
#         print(c)
# c=add()
# c.addition(10,20)
#
# #Sub
# class sub:
#     def substraction(self,a,b):
#         c=a-b
#         print(c)
# ob=sub()
# ob.substraction(20,10)
#
# #Multiplication
# class multi:
#     def multiplication(self,a,b):
#         c=a*b
#         print(c)
#
# object=multi()
# object.multiplication(10,2)
#
# class div:
#     def division(self,g,m):
#         n=g/m
#         print(n)
# obj=div()
# obj.division(60,10)

class add:
    def addition(self):
        a=10
        b=20
        self.c=a+b
        print("c=",self.c)

class sub(add):
    def substraction(self):
        self.addition()
        d=25
        self.e=self.c-d
        print("e=",self.e)

class multi(sub):
    def multiplication(self):
        self.substraction()
        f=4
        self.g=self.e*f
        print("g=",self.g)

class div(multi):
    def division(self):
        self.multiplication()
        m=2
        self.n=self.g/m
        print("n=",self.n)

object=div()
object.division()
