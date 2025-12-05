'''
1.datatype and variables
2.control statment
3.control loop
4.functions
5.List operations
6.oops concept
7.exceptions
8.File handling
9.Multithreading
10.decorators
11.generators
12.types of error
13.regular expression
'''
#**Multithreading**
#Multithreading - (Execution of threads / functions simulatanously) Is achived by declaring 2 or more functions to be executed simultaneouslyto reduce time and space.
#syntax: -  variable = threading.Thread(target=functionname, args=[])
a = 10
b = 20
c = 10
print(id(a))
print(id(b))
print(id(c))

import threading as th
def test1():
    print("Hello")
def test2():
    print("hi")


t1 = th.Thread(target=test1, args=[])

t2 = th.Thread(target=test2, args=[])

t1.start()

t2.start()
#** *Traffic signal **

red(20 sec), yellow(20 sec), green,20 sec)
def red():
    print("red")
def yellow():
    print("yellow")
def green():
    print("green")
import threading as th

t1 = th.Timer(20.0, red)

t2 = th.Timer(20.0, yellow)

t3 = th.Timer(20.0, green)

t1.start()

t2.start()

t3.start()
'''
** ** ** ** ** ** ** ** ** ** ** *Decorators ** ** ** ** ** ** ** ** ** ** ** **

Decorators: - modification
to
function.

old
house - -->decorate - --->modify(same
house
with some modification)

Function - -->decorator - -->modification
to
function.

e.g

>

def outer():
    def inner():
        print("hello")


return inner()

> a = outer()
> b = a()
> print(b)

or

>

def outer(a):
    def inner(b):
        return a + b


return inner()

> g = outer(5)
> h = g(3)
> print(h) - --8

e.g


def hello_decorator(func):
    def inner1():
        print("wel to mit")
        func()

    return inner1


def test():
    print("wel to exp")


a = hello_decorator(test)

a()

function - -->decorator - -->function
with modification

** ** ** ** ** ** ** ** ** *Generators ** ** ** ** ** ** ** ** ** ** *

is a
function
that
returns
an
iterator
using
yield keyword.

e.g


def test():
    yield statement


1.


def test():
    yield 1
    yield 2
    yield 3


for i in test():
    print(i)

or

def test():
    yield 1
    yield 2
    yield 3


x = test()

print(next(x))
print(next(x))
print(next(x))

'''







