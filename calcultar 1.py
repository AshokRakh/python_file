from scipy.constants import value


def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    return a/b

print("select opertion:\n"
      "1.addition\n"
      "2.substraction\n"
      "3.division\n"
      "4.multiplication")
ch=(int(input('enter your choice:-')))
select1=int(input('select first number:-'))
select2 = int(input('select second number:-'))
if ch==1:
    print('value1','+','value','=',
          add(select1,select2))
if ch==2:
    print('value1','-','value','=',
          sub(select1,select2))
if ch==3:
    print('value1','/','value','=',
          div(select1,select2))
if ch==4:
    print('value1','*','value','=',
          mul(select1,select2))




'''

print("select opertion:\n"
      "1.addition\n"
      "2.substraction\n"
      "3.division\n"
      "4.multiplication")
ch=(int(input('enter your choice:-')))



if ch==1:
    print('your choice is addtion:-')
    select1=int(input('select first number:-'))
    select2 = int(input('select second number:-'))
    addition=select1 + select2
    print('total addition ',addition)
if ch==2:
    print('your choice is substraction:-')
    select1=int(input('select first number:-'))
    select2 = int(input('select second number:-'))
    addition=select1 - select2
    print('total substraction ',addition)

if ch==3:
    print('your choice is division:-')
    select1=int(input('select first number:-'))
    select2 = int(input('select second number:-'))
    addition=select1 / select2
    print('total division ',addition)
if ch==4:
    print('your choice is multiplication:-')
    select1=int(input('select first number:-'))
    select2 = int(input('select second number:-'))
    addition=select1 * select2
    print('total multiplication ',addition)

'''