#Is relation inheritance
class parent:
    def height(self):
        print("tall")
    def language(self):
        print("English")
class child(parent):
    def color(self):
        print("fair")

object=child()
object.color()
object.height()
object.language()

#Has Relation Inheritance
class parent:
    def height(self):
        print("short")

    def color(self):
        print("Fair")

class child:
    def language(self):
        print("english")
        p=parent()
        p.height()
        p.color()

obj=child()
obj.language()

#Multiple Inheritance in python

class parent1:
    def height(self):
        print("medium")

class parent2:
    def color(self):
        print("fair")

class child(parent1,parent2):
    def languange(self):
        print("English")

c=child()
c.color()
c.height()
c.languange()


#multilevel inheritance

class parent1:
    def height(self):
        print("medium")

class parent2(parent1):
    def color(self):
        print("pink")

class parent3(parent2):
    def language(self):
        print("english")

obj=parent3()
obj.language()
obj.color()
obj.height()