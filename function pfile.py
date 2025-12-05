'''
#function in python
def text():
    print('welcome to python')
    print('ashok')
print(text())

#1.function with default parameter
def testdata():
                a=100
                b=200
                print(a)
print(testdata())

#2.Function with parametar
def test(a):
    print(a)
print(test(50))

def test(a):
    b=200
    print(a)
    print(b)
print(test(1010))
#3.function with multiple parameter
def text(a,b,c,f):
    d=a+b+c*f
    print(d)
print(text(10,13,11,5))

#4.function with default value
def text(country='india'):
    print(country)
print(text())
print(text('usa'))
print(text('bharat'))

#5.function with arbitray argument
def test(*kid):
    print('my son is',kid[2])
print(test('ashok','santosh','ganesh','rutu'))

#6.function with keyword argument

def text(c1,c2,c3):
    print('my child is',c2)
print(text('ashok','santosh','ganesh'))

#7.function with arbitary keyword argument
def text(**kid):
    print('my name is',kid['lname'])
print(text(fname='raj',mname='ravi',nname='amol',lname='ashok'))

#8.passing list as an argument to an function

l=['apple','Banana','jfruit']
def text(food):
    for i in food:
        print(i)
print(text(l))

#9.Recursive function
def text():
    print('my name is ashok')
    text()
print(text())

'''
#10.lambda function
def x(a):
    print(a+10)
print(x(5))

# use lambda function

AA=lambda x,y:x*y
print(AA(12,23))

s=lambda a:a*15
print(s(15))