#is achived declaring data members into its corresponding methods/objects
#all python programms
#e.g
class test:
    def add(self):
        a=100
        b=200
        c=a+b
        print(c)

    def sub(self):
        a=100
        b=200
        c=a-b
        print(c)

object=test()
object.add()
object.sub()