
# import pandas as pd
# data1 = {'col1': [1, 2, 3], 'col2': [4, 5, 6]}
# df1 = pd.DataFrame(data1)
# print("DataFrame from dictionary:\n", df1)

import time
import threading
#
# def redlight():
#     time.sleep(5)
#     print("red light")
#
# def yellowlight():
#     time.sleep(7)
#     print("yellow light")
#
# def greenlight():
#     time.sleep(10)
#     print("green light")
#
# a = threading.Thread(target=redlight)
# b = threading.Thread(target=yellowlight)
# c = threading.Thread(target=greenlight)
# a.start()
# b.start()
# c.start()



def printletters():
    L = ["a", "b", "c", "d", "e"]
    for i in L:
        print(i)
        time.sleep(1)

def printnumbers():
    L = [1,2, 3, 4, 5]
    for j in L:
        print(j)
        time.sleep(1)

a = threading.Thread(target=printletters)
b = threading.Thread(target=printnumbers)

a.start()
b.start()

# a.join()
# b.join()

print("hello")