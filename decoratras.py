
def hello_decorator(func):
    def inner1():
        print("wel to mit")
        func()
    return inner1
def test():
    print("wel to exp")
a = hello_decorator(test)
# calling the function
a()
#***Generators *** is a function that returns an iterator using yeild keyword.
#exp
def test():
    yield statement
def test():
    yield 1
    yield 2
    yield 3
for i in test():
    print(i)
def test():
    yield 1
    yield 2
    yield 3
x = test()
print(next(x))
print(next(x))
print(next(x))
