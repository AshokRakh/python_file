
#** ** ** ** ** ** *how to check standard keyword in python?
import keyword

data = keyword.kwlist
print(data)

# exp if , for, while, def
#** ** ** *Different types of exceptions in python:
#Exceptions are raised when some internal events occur which change the normal flow of the program.

#1.
#SyntaxError: This exception is raised when the interpreter encounters a syntax error in the code, such as a misspelled keyword, a missing colon, or an unbalanced parenthesis.
#e.g: -
amount = 10000

if amount > 2999
    print("You are eligible to purchase Dsa Self Paced")

#2.TypeError: This exception is raised when an operation or function is applied to an object of the wrong type, such as adding a string to an integer.

x = 5
y = "hello"
z = x + y

#3.NameError: This exception is raised when a variable or function name is not found in the current scope.

e.g
>

def test():
    print("welcome to exp")

> print(testnew())

#4.Index Error: This exception is raised when an index is out of range for a list, tuple, or other sequence types.

e.g: -

> L = [1, 2, 3, 4, 5]

> print(L[7]) - --Index
error

#5.KeyError: This exception is raised when a key is not found in a dictionary.

#e.g: -

> d = {1: 100, 2: 200, 3: 400}

> print(d[8]) - --key
error

#6.ValueError: This exception is raised when a function or method is called with an invalid argument or input, such as trying to convert a string to an integer when the string does not represent a valid integer.

#e.g
a = "swap"

print(float(a))

#7.AttributeError: This exception is raised when an attribute or method is not found on an object, such as trying to access a non - existent attribute of a


class instance.

>

class parent:
    def colour(self):
        print("fair")

    def height(self):
        print("tall")

> c = parent()
> c.colour()
> c.height()
> c.language()

#8.IOError: This exception is raised when an I / O operation, such as reading or writing a file, fails due to an input / output error.

#e.g
#> data = pandas.write_csv(r"C:\Users\admin\Desk\exceptions.txt")
#data = pandas.read_csv(r"C:#\Users\admin\Desk\exceptions.txt")

#9.zerodivisionerror - This exception is raised when an attempt is made to divide a number by zero.

e.g: -

marks = 10000
a = marks / 0
print(a)

#10.Import Error: This exception is raised when an import statement fails to find or load a module
#e.g
#pandas, numpy, scipy, matplotlib

> import pandas

#** ** ** ** ** ** ** How to handle Exceptions?
#Syntax: -
try:
# statement(s)
except IndexError:
# statement(s)
except ValueError:
# statement(s)


#e.g
#ATM -->card - -pin -->credit, debit, balance check, forgot pass, mini

#1.
x = 5
y = "hello"
try:
    z = x + y
except TypeError:
    print("Error: operation on x,y,z")

#2.
a = [1, 2, 3]
try:
    print("Second element", (a[1]))
    print("Fourth element", (a[3]))
except:
    print("An Index error  occurred")

#3.


def fun(a):
    if a < 4:
        b = a / (a - 3)
        print("Value of b = ", b)


try:
    fun(3)
    fun(5)
except ZeroDivisionError:
    print("ZeroDivisionError Occurred and Handled")
except NameError:
    print("NameError Occurred ")

#4.Function which returns a / b


def AbyB(a, b):
    try:
        c = ((a + b) / (a - b))
    except ZeroDivisionError:
        print("a/b result in 0")
    else:
        print(c)


# Driver program to test above function
AbyB(2.0, 3.0)
AbyB(3.0, 3.0)

#5.Python program to demonstrate finally
try:
    k = 5 / 0
    print(k)
except ZeroDivisionError:
    print("Can't divide by zero")
finally:
    print('This is always executed')

#e.g ATM machine -->card -->pincode(1234) -->1235 -->credit, debit, bcheck, fp->your password is incorrect atm is blocked for 24 hrs - -->Homepage bank
#app - -->username -->password - -->login success / login failed
#exception - -(please enter your username or password)
#1.credit 2.debit 3.balance check 4.forgotpass 5.mini statment
#enter your choice -
#exception: - please enter your choice
#enter your choice = 1
#your choice is credit.
#enter your accountno - 12345
#enter your amount =
#exception("enter your accountno and amount")










