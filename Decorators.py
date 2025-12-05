##Modification to an function is called as decorators

#Normal non-paremetrized/default function
def test():
    print("wel to exp")
# print(test())

def hello_decorator(func):
    def inner1():
        print("welcome to mit")
        func()
    return inner1()

# def test():
#     print("welcome to exponent")
func()
a=hello_decorator(test)
#Calling the function
# a()
