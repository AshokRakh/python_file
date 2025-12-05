data=open('file.txt','w')
data.write('omkar ')
data.close()
d=open('file.txt','r')
print(d.read())
# #

# #** ** *file handling in python ** ** ** *
# #variable = open(filename, mode)
#
# #1.create new file
# data = open("file.txt", "x")
#
# #2.insert data into file
# data = open("file.txt", "w")
# data.write("welcome to exponent")
# data.close()
#
# #3.read data from file
#
# data = open("file.txt", "r")
# print(data.read())
#
# #4.add new data same file(append)
#
# data = open("file.txt", "a")
# data.write("welcome to mit")
# data.close()
# data = open("file.txt", "r")
# print(data.read())
#
# #5.with function: -
#
# with open("file.txt", "w") as f:
#     f.write("welcome to python")
#     f.close()
#
# with open("file.txt", "r") as f:
#     print(f.read())
#
# #6.function declaration: -
# def test(f):
#     with open(f, "r") as t:
#         print(t.read())
# print(test("file.txt"))
#
# #7.readline: -
# def test(f):
#     with open(f, "r") as t:
#         data = t.readline()
#         for i in data:
#             print(i.split())
# print(test("file.txt"))
#
# #8.readlines: -
# def test(f):
#     with open(f, "r") as t:
#         data = t.readlines()
#         for i in data:
#             print(i.split())
#
#
# print(test("file.txt"))