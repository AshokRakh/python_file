##Execution of threads in simultaneous manner

# import threading as th
# def test():
#     print("Hello")
#
# def test1():
#     print("Hiii")
#
# t1=th.Thread(target=test,args=[])
# t2=th.Thread(target=test1,args=[])
# t1.start()
# t2.start()

def red():
    print("red")

def yellow():
    print("yellow")

def green():
    print("green")

import threading as th

t1=th.Timer(20.0,red)
t2=th.Timer(40.0,yellow)
t3=th.Timer(60.0,green)

t1.start()
t2.start()
t3.start()