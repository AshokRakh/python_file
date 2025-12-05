'''
class car:
    def color(self):
        print('my car color is red')
    def brand(self):
        print('my car brand is suv')
    def price(self):
        print('car price is 100000')

a=car()
a.brand()
a.price()
a.color()

class test1:
    def color(self):
        print('blue')

class test2:
    def brand(self):
        print('safari')
        a=test1()
        a.color()

c=test2()
c.brand()
#data hiding not run
class test1():
    def __color(self):
        print('black')

t=test1()
t._test1__color()
class test2:
    def model(self):
        a=test1()
        a.color()

t=test2()
t.model()

#encapsulation
class cal:
    def add(self):
        a=12
        b=15
        c=a+b
        print(c)
    def sub(self):
        d=33
        e=22
        f=d-e
        print(f)

c=cal()
c.sub()
c.add()
class ashok:
    def __init__(self,model,color,price):
        self.model=model
        self.color=color
        self.price=price
    def car(self):
        print('my car is',{self.model},'color is',{self.color},'and price',{self.price})

aa=ashok('suv','red',10000000000)
aa.car()




class cal():
    def add(self):
        global c
        a = 10
        b = 20
        c = a + b
        print('add val=',c)

class cal1(cal):
    def sub(self):
        global e
        d = 10
        e = c - d
        print('sub value=',e)

class cal2(cal1):
    def mul(self):
        global h
        f = 40
        h = e * f
        print('mul val=',h)

class cal3(cal2):
    def div(self):
        m = 10
        p = h / m
        print('div val=',p)
z = cal3()
z.add()
z.sub()
z.mul()
z.div()
# is relation inheratnce
class parent:
    def color(self):
        print('fair')
    def lan(self):
        print('english')
class paraent1(parent):
    def hight(self):
        print('tall')

aa=paraent1()
aa.lan()
aa.hight()
aa.color()

# has relation inheratance

class parent:
    def color(self):
        print('black')
    def height(self):
        print('tall')
class child:
    def lan(self):
        p=parent()
        p.color()
        p.height()
        print('english')

aa=child()
aa.lan()



#multiple inhertance
class parent:
    def color(self):
        print('red')
class parent1:
    def height(self):
        print('tall')
class child(parent,parent1):
    def lan(self):
        print('Marathi')
aa=child()
aa.height()
aa.color()
aa.lan()

#multilevel inheratnce

class parent:
    def color(self):
        print('black')
class parent1(parent):
    def height(self):
        print('tall')
class child(parent1):
    def lan(self):
        print('Marathi')

aa=child()
aa.color()
aa.height()
aa.lan()

class parent:
    def ashok(self,surname,age):
        print(surname,age)
aa=parent()
aa.ashok('rakh',27)


from multipledispatch import dispatch
class test:
    @dispatch(str,float)
    def run(self,a,b):
        print(a,b)
    @dispatch(int,int,int)
    def run(self,a,b,c):
        print(a,b,c)
aa=test()
aa.run('ashok',12.23)
aa.run(11,122,34)


class parent:
    def color(self):
        print('redd')
    def height(self):
        print('tall')
class child(parent):
    def lang(self):
        print('english')
    def color(self):
        print('fair')

aa=child()
aa.color()
aa.lang()
aa.height()
'''

