
##### Findall #####
# import re
# s="the rain in india"
# data=re.findall("ra",s)
# print(data)
# if data:
#     print("yes")
# else:
#     print("no")

### Search ####
# /s for special character space
# import re
# a="The rain in India"
# data=re.search("\s",a)
# print(data)
# if data:
#     print("we have data available")
#
# import re
# a="the rain in india"
# data=re.search('\s',a)
# print(data)
# if data:
#     print("data is available")
# else:
#     print("no available")
#
# #### Start with ####

# import re
# a="the rain in india"
# data=re.search("^rain",a)
# print(data)

##### Ends with #####
#
# import re
# a="the rain in india"
# data=re.search("india$",a)
# print(data)


###### starts middle End ####
# import re
# a="the rain in india"
# data=re.search("^the.*india$",a)
# print(data)


##### the world begin with letter ###
# import re
# a="the rain in India"
# data=re.search(r"\bI\w+",a)
# print(data)
# print(data.group())
# print(data.span())
# print(data.string)


####### Split #######
# import re
# a="the rain in india"
# data=re.split("\s",a,2)
# print(data)

#### Sub ####
# import re
# a="the rain in india"
# data=re.sub("\s","9",a)
# print(data)


######### Sub in 2 ######
# import re
# a="the rain in india"
# data=re.sub("\s","9",a,2)
# print(data)
#
# x=" Hello World"
# b=x.strip()
# b

# vowel = ['a', 'e', 'i', 'o', 'u']
# word = "programming"
# count = 0
# for character in word:
#     if character in vowel:
#         count += 1
# print(count)
#
# vowel = ['a', 'e', 'i', 'o', 'u']
# word = "programming"
# count = 0
# for character in word:
#     if character not in vowel:
#         count += 1
# print(count)

#Fibonacci Series
# a,b=0,1
# while a<=50:
#     print(a,end=" ")
#     a,b=b,a+b
#
#function with multiple parameter
# def fibo(a,b):
#     while a<=50:
#         print(a,end=" ")
#         a,b=b,a+b
# fibo(0,1)

#No pararameter
# def fibo():
#     a, b = 0, 1
#     while a<=50:
#         print(a,end=" ")
#         a,b=b,a+b
# fibo()

# def fibo(n):
#     l=[0]
#     return l[:n]
# n=len([1,2,1,3,4,1,1,1,5])
# result=fibo(n)
# print(result)

# l=[[1, 2, 1, 3, 4, 1, 1, 1, 5]]
# def fibonacci(custom_list,n):
#     fib=custom_list[:]
#     while len(fib)<n:
#         fib.append(fib[-1]+fib[-2])
#     return fib
# custom_list=[1,2,1,3,4,1,1,1,5]
# fib_series=fibonacci(custom_list,20)
# print(fib_series)

def fibonacci(custom_list,n):
    fib=custom_list[:]
    while len(fib)<n:
        fib.append(fib[-1]+fib[-2])
    return fib
custom_list=[1,2,1,3,4,1,1,1,5]
fib_series=fibonacci(custom_list,15)
print(fib_series)