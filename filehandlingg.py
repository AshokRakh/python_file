# data=open("file.txt","x")
# # print(data)
# data.write("I am omkar I am from satara I have done my graduation.")
# # data=open("file.txt","w")
# # data.write(" I am rani I am from yavatmal I have completed my graduation from amaravati university in 2021 then I join the --- organization and I have 3+ years of experience")
# # data.close()
# #
# data=open("file.txt","r")
# print(data.read())
#
# # data=open("file.txt","a")
# # data.write("welcome to home")
# # data.close()
# #
# # data=open("file.txt","r")
# # print(data.read())
#
# with function
#
# with open("file.txt","w") as f:
#                                f.write("welcome to python")
#                                f.close()
# #
# # with open("file.txt","r") as f:
# #     print(f.read())
#
# #6.function declaration
#
# # def test(f):
# #     with open(f,"r") as t:
# #         print(t.read)
# #
# # print(test("file.txt"))
#
# #7.readline
# # def test(f):
# #     with open(f,"r") as t:
# #         data=t.readline()
# #         for i in data:
# #             print(i.split())
# #
# # print(test("file.txt"))
#
# #8.readlines
#
# # def test(f):
# #     with open(f,"r") as t:
# #         data=t.readlines()
# #         for i in data:
# #             print(i.split())
# #
# # print(test("file.txt"))
#
# # File Handling in Python: All Essential Functions Python provides several built -
# # in functions and methods for file handling.Here's a comprehensive list of file operations:
#
# ## Opening and Closing Files
# #1. * open() * - Opens a file and returns a file object python
# file = open(filename, mode)
#
# #2. * close() * - Closes an opened file python
# file.close()
# #
# # ## File Modes
# # - 'r' - Read(default)
# # - 'w' - Write(truncates existing file)
# # - 'a' - Append
# # - 'x' - Exclusive creation(fails if file exists)
# # - 'b' - Binary mode
# # - 't' - Text mode(default)
# # - '+' - Updating(read / write)
# #
# # ## Reading Files
# #
# # 3. * read() * - Reads entire file or specified number of bytes python
# content = file.read([size])
#
# #4. * readline() * - Reads a single line python
# line = file.readline()
#
# #5. * readlines() * - Reads all lines into a list python
# lines = file.readlines()
#
# #6. * Iterating through lines * (memory efficient) python
# for line in file:
#     print(line)
#
# ## Writing Files
#
# #7. * write() * - Writes a string to the file python
# file.write(string)
#
# #8. * writelines() * - Writes a list of strings to the file python
# file.writelines(list_of_strings)
#
# ## File Position
#
# #9. * tell() * - Returns current file position python
# position = file.tell()
#
# #10. * seek() * - Changes file position python
# file.seek(offset[, whence])
#
# #- whence: 0(start), 1(current), 2(end)
#
# ## File Information
#
# 11. * fileno() * - Returns integer file descriptor python
# fd = file.fileno()
#
# #12. * isatty() * - Returns True if connected to a terminal python
# is_terminal = file.isatty()
#
# #13. * truncate() * - Resizes the file to given size python
# file.truncate([size])
#
# ## File System Operations
#
# #14. * os.rename() * - Renames a filepython
# import os
#
# os.rename(old_name, new_name)
#
# #15. * os.remove() * - Deletes a file python
# os.remove(filename)
#
# #16. * os.path.exists() * - Checks if file exists python
# os.path.exists(filename)
#
# #17. * os.path.getsize() * - Gets file  size in bytes python
# os.path.getsize(filename)
#
# ## Best Practices with Context Manager
#
# #18. * with statement * (recommended way)python
#     with open(filename, mode) as file:
# # file operations here
# # file automatically closed
#
#
# ## Binary File Operations
#
# #19. Reading / writing binary data python
# with open('file.bin', 'rb') as f:
#     data = f.read()
#
# ## Working with Directories
#
# #20. * os.listdir() * - Lists directory contents python
# os.listdir(path)
#
# #21. * os.mkdir() * - Creates a directory python
# os.mkdir(dirname)
#
# #22. * os.rmdir() * - Removes a directory python
# os.rmdir(dirname)
#
# ## Temporary Files
#
# #23. * tempfile module * - For temporary files python
# import tempfile
#
# temp = tempfile.TemporaryFile()
#
# ## File Path Manipulation
#
# #24. * os.path * module functions:
# # - os.path.join() - Joins path components
# # - os.path.split() - Splits path into head and tail
# # - os.path.splitext() - Splits extension
# # - os.path.abspath() - Gets absolute path
# # - os.path.dirname() - Gets directory name
# #
# # ## Advanced File Handling
#
# #25. * mmap module * - Memory - mapped files python
# import mmap
#
# with open('file.txt', 'r+') as f:
#     mm = mmap.mmap(f.fileno(), 0)
#
# #26. * pickle module * - Object serialization python
# import pickle
#
# with open('data.pkl', 'wb') as f:
#     pickle.dump(obj, f)
#
# #27. * json module * - JSON file handling ```python
# import json
#
# with open('data.json', 'w') as f:
#     json.dump(data, f)