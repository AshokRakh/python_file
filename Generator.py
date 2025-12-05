##function with a yield keyword is called as generator
#generator will iterate multiple values in it
#Generator is a function that returns an iterator using yeild keyword.
# def test():
#     yield 1
#     yield 2
#     yield 3
#
# for i in test():
#     print(i)

def test():
    yield 1
    yield 2
    yield 3

x=test()
print(next(x))