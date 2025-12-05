# 1.Write a python program to convert temperature from Fahrenheit to Celsius degrees.
# fahrenheit = float(input("Enter temperature in Fahrenheit: "))
# celsius = (fahrenheit - 32) * 5/9
# print(f"{fahrenheit}°F is {celsius:.2f}°C")

#Write a python program to convert temperature from  Celsius to Fahrenheit degrees.
# celcius=int(input("enter the temperature in celcius"))
# F=(celcius*5/9)+32
# print("temperature in farenheit is",F)

# 2.write a python program that reads a number in inches and converts it to meters.
#inches=float(input("Enter the lenght in inches: "))
# meters=inches*0.0254
# print(meters)


# 3.write a python program to convert minutes into years and days.
# minutes = int(input("Enter minutes: "))
# years = minutes // (60 * 24 * 365)
# remaining_minutes = minutes % (60 * 24 * 365)
# days = remaining_minutes // (60 * 24)
# print(f"{minutes} minutes is approximately {years} years and {days} days")

# 4. Problem statement -
# Enter username-
# Enter password -
# If username is swap and password is 1234
# Then login successfully otherwise failed
# username = input("Enter username: ")
# password = input("Enter password: ")
# if username == "swap" and password == "1234":
#     print("Login successful")
# else:
#     print("Login failed")

# 5.Write a Python program to count the number of even and odd numbers in a series of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even = odd = 0
for num in numbers:
    if num % 2 == 0:
        even += 1
    else:
        odd += 1
print(f"Even numbers: {even}, Odd numbers: {odd}")


# 6.Write a Python program to get the Fibonacci series between 0 and 50.
# a, b = 0, 1
# while a <= 50:
#     print(a, end=' ')
#     a, b = b, a + b

# 7.Write a Python program that checks whether a specified value is contained within a group of values.
# def is_in_group(value, group):
#     return value in group
# group = [1, 5, 8, 3]
# print(is_in_group(5, group))  # True
# print(is_in_group(10, group))  # False


# 8.Write a Python program that will accept the base and height of a triangle and compute its area.
# base = float(input("Enter base: "))
# height = float(input("Enter height: "))
# area = 0.5 * base * height
# print(f"Area of triangle: {area}")

# 9.Write down function to find out whether given no is even and odd?
# def is_even_odd(num):
#     return "Even" if num % 2 == 0 else "Odd"
# print(is_even_odd(5))  # Odd

# 10.Write down function to swap two values?

# def swap(a,b):
#     return b,a
# a,b=swap(20,10)
# print(a,b)
# def swap(a, b):
#     return b, a
#
# x, y = 5, 10
# x, y = swap(x, y)
# print(x, y)  # 10 5

# 11.Write function to find out whether given no is divisible by 3,5 and 7?
# def divisible(number):
#     # Check if the number is divisible by 3, 5, and 7
#     if number % 2 == 0 and number % 3 == 0 and number % 6 == 0:
#         return True
#     else:
#         return False
#
# # Input from the user
# number = int(input("Enter a number: "))
#
# # Check and print the result
# if divisible(number):
#     print(number,"True")
# else:
#      print(number,"false")
#
# def is_divisible(num):
#     return num % 3 == 0 and num % 5 == 0 and num % 7 == 0
#
# print(is_divisible(105))  # True



# 12.Write a Python program to construct the following pattern, using a nested for loop.
#
# *
# * *
# * * *
# * * * *
# * * * * *
# for i in range(0,5):
#     for j in range(0,i+1):
#         print("*",end=" ")
#     print()

# for i in range(1, 6):
#     for j in range(i):
#         print('*', end=' ')
#     print()


# 13.Write a Python program that accepts a word from the user and reverses it.
# a=input("enter the word=")
# print(a[::-1])
# word = input("Enter a word: ")
# print(word[::-1])


# 14.Write a Python program that calculates the area of a circle based on the radius entered by the user.
# radius=float(input("enter the radius"))
# area_of_circle=3.14*radius**2
# print(area_of_circle)
# import math
# radius = float(input("Enter radius: "))
# area = math.pi * radius ** 2
# print(f"Area: {area:.2f}")


# 15.Write a Python program that accepts the user's first and last name and prints them in reverse order with a space between them
# last=input("enter the l name")
# first=input("enter the f name")
# print(last,first)
#
# first = input("First name: ")
# last = input("Last name: ")
# print(f"{last} {first}")


# 16.Write a Python program that accepts a sequence of comma-separated numbers from the user and generates a list and a tuple of those numbers.
# values = input("Enter comma-separated numbers: ")
# num_list = [int(x) for x in values.split(',')]
# num_tuple = tuple(num_list)
# print("List:", num_list)
# print("Tuple:", num_tuple)

# numbers =input("Enter a sequence : ")
# list = numbers.split(',')
# l = [i for i in list]
# tuple = tuple(l)
# print(f"List: {l}")
# print(f"Tuple:{tuple}")


# 17.Write a Python program that accepts a filename from the user and prints the extension of the file.
# filename = input("Enter filename: ")
# ext = filename.split('.')[-1]
# print("Extension:", ext)

# filename = input("Enter the filename: ")
# extension = filename.split(".")[-1]\
#     if "." in filename \
#     else "No extension found"
# print(f"The file extension is: {extension}")


# 18.Write a Python program to display the first and last colors from the following list.
# color_list = ["Red","Green","White" ,"Black"]
#print(color_list[0],color_list[3])

# color_list = ["Red","Green","White","Black"]
# print(f"First: {color_list[0]}, Last: {color_list[-1]}")


# 19.Write a Python program to display the examination schedule. (extract the date from exam_st_date).
# exam_st_date = (11, 12, 2014)
# Sample Output : The examination will start from : 11 / 12 / 2014
# a=exam_st_date[0]
# b=exam_st_date[1]
# c=exam_st_date[2]
# print(a,"/",b,"/",c)

# exam_st_date = (11, 12, 2014)
# print(f"The examination will start from: {exam_st_date[0]} / {exam_st_date[1]} / {exam_st_date[2]}")


# 20.Write a Python program that accepts an integer (n) and computes the value of n+nn+nnn.
# n = input("Enter a number: ")
# result = int(n) + int(n*2) + int(n*3)
# print(result)

# n=int(input("enter the value"))
# print(n+n*n+n*n*n)



# 21.Write a Python program that prints the calendar for a given month and year.
#Note : Use 'calendar' module.
# import calendar
# years=int(input("enter the years"))
# months=int(input("enter the months"))
# print(calendar.month(years,months))

# import calendar
# year = int(input("Enter year: "))
# month = int(input("Enter month: "))
# print(calendar.month(year, month))

# 22.Write a Python program to calculate the number of days between two dates.
# Sample dates : (2014, 7, 2), (2014, 7, 11)
# Expected output : 9 days
from datetime import date
# date1=date(2014,7,2)
# date2=date(2014,7,11)
# print(date2-date1)

# from datetime import date
# date1 = date(2014, 7, 2)
# date2 = date(2014, 7, 11)
# delta = date2 - date1
# print(delta.days, "days")


# 23.Write a Python program to get the volume of a sphere with radius six.
# import math
# radius = 6
# volume=(4/3)3.14(6**3)
# print("volume of Sphere having radius 6 =",volume)

# import math
# radius = 6
# volume = (4/3) * math.pi * radius ** 3
# print(f"Volume: {volume:.2f}")


# 24.Write a Python program to calculate the difference between a given number and 17. If the number is greater than 17, return twice the absolute difference.
# def difference(n):
#     diff = n - 17
#     return 2 * abs(diff) if n > 17 else abs(diff)
#
# print(difference(22))  # 10



# 25.Write a Python program to test whether a number is within 100 of 1000 or 2000.
# n=int(input("enter the number"))
# a=lambda n:abs(n-1000)<=100 and abs(n-2000)<=100
# print(a)

# def near_thousand(n):
#     return (abs(1000 - n) <= 100) or (abs(2000 - n) <= 100)
#
# # # Test the function
# num = int(input("Enter a number: "))
# if near_thousand(num):
#     print(f"{num} is within 100 of 1000 or 2000")
# else:
#     print(f"{num} is NOT within 100 of 1000 or 2000")
# ##
# def is_near(num):
#     return (abs(1000 - num) <= 100) or (abs(2000 - num) <= 100)
#
# print(is_near(1050))  # True

# 26.Write a Python program to sum three given integers. However, if two values are equal, the sum will be zero.
# a=10
# b=10
# c=30
# if a==b or b==c or c==a:
#     print(0)
# else:
#     print(a+b+c)

# def sum_three(a, b, c):
#     return 0 if a == b or b == c or a == c else a + b + c
#
# print(sum_three(2, 3, 2))  # 0


# 27.Write a Python function to multiply all the numbers in a list.
# a=1
# list=[1,4,6,8]
# for i in list:
#     a*=i
# print(a)

# def multiply_list(numbers):
#     result = 1
#     for num in numbers:
#         result *= num
#     return result
#
# print(multiply_list([1, 2, 3, 4]))  # 24


# 28.Write a Python program to reverse a string.
# Sample String: "1234abcd"
# Expected Output: "dcba4321”

# string="RaniUdawant"
# a=string[::-1]
# b=str(a)
# print(b)

# b=str(a)
# print(b)
# def reverse_string(s):
#     return s[::-1]
#
# sample = "1234abcd"
# print(reverse_string(sample))

# def reverse_string(s):
#     return s[::-1]
#
# print(reverse_string("1234abcd"))  # "dcba4321"

# 29.Write a Python function to check whether a number falls within a given range
# def in_range(num, start, end):
#     return start <= num <= end
#
# print(in_range(12, 1, 10))  # True

# def in_range(num, start, end):
#     return start <= num <= end
#
# print(in_range(5, 1, 10))  # True


# 30.Write a Python function to find the maximum of three numbers.
# def number(a,b,c):
#     return max(a,b,c)
# print(number(39,5,90))

# def max_of_three(a, b, c):
#     return max(a, b, c)
#
# print(max_of_three(5, 10, 3))  # 10



# 31.Write a Python program to sum two integers. However, if the sum is between 15 and 20 it will return 20.

#def number(a,b):
#     c=a+b
#     return 20 if 15<=c<=20 else c
# print(number(10,9))

# def special_sum(a, b):
#     sum = a + b
#     return 20 if 15 <= sum <= 20 else sum
#
# print(special_sum(10, 6))  # 20

# 32.Write a Python program that checks whether a string represents an integer or not.
# Expected Output:
# Input a string: Python
# The string is not an integer.

#def string(python):
#     return python.isdigit()
# print(string('20'))
# s = input("Input a string: ")
#
# if s.isdigit():
#     print("The string is an integer.")
# else:
#     print("The string is not an integer.")

# def is_integer(s):
#     return s.isdigit()
#
# print(is_integer("123"))  # True


# 33.Write a Python program that reads two integers representing a month and day and prints the season for that month and day.
# Sample:-
# Input the month (e.g. January, February etc.): july
# Input the day: 31
# Season is autumn
#
# month = input("Input the month: ").lower()
# day = int(input("Input the day: "))
#
# if month in ('dec', 'jan', 'feb'):
#     season = 'winter'
# elif month in ('mar', 'apr', 'may'):
#     season = 'spring'
# elif month in ('jun', 'jul', 'aug'):
#     season = 'summer'
# else:
#     season = 'autumn'
#
# # Adjust for equinoxes/solstices
# if (month == 'mar' and day >= 20) or (month == 'jun' and day < 21):
#     season = 'spring'
# elif (month == 'jun' and day >= 21) or (month == 'sep' and day < 22):
#     season = 'summer'
# elif (month == 'sep' and day >= 22) or (month == 'dec' and day < 21):
#     season = 'autumn'
#
# print("Season is", season)



# 34.Write a Python program to find the median of three values.
# Expected Output:
#
# Input first number: 15
# Input second number: 26
# Input third number: 29
# The median is 26.0
# first=int(input("first number:"))
# second=int(input("second number:"))
# third=int(input("third number:"))
# median=([first,second,third])[1]
# print(median)

#function with multiple parameter
# def median(a,b,c):
#     return (a,b,c)[1]
# m=median(25,30,35)
# print(m)

#function with default parameter
# def median():
#     a=23
#     b=30
#     c=40
#     return (a,b,c)[1]
# print(median())

# def median_of_three(a, b, c):
#     return sorted([a, b, c])[1]
#
# print(median_of_three(15, 26, 29))  # 26

# 35.Write a program to find the given number is positive or negative
#number=int(input("enter the no="))
# if number>0:
#     print("positive")
# else:
#     print("negative")

# num = float(input("Enter a number: "))
# print("Positive" if num > 0 else "Negative" if num < 0 else "Zero")


# 36.Write a program to check if the given number is palindrome or not.

# s = 'nayana' #string
# if s == s[::-1]:
#     print("Yes")
# else:
#     print("No")

# num = input("Enter a number: ")
# print("Palindrome" if num == num[::-1] else "Not Palindrome")

# 37.Write a program to check if the given number is Armstrong or not.
#armstrong(number):
#     num_str = str(number)
#     num_digits = len(num_str)
#     armstrong_sum = sum(int(digit) ** num_digits for digit in num_str)
#
#     return armstrong_sum == number

#
# # Input from user
# num = int(input("Enter a number: "))
#
# # Check and print result
# if is_armstrong(num):
#     print(f"{num} is an Armstrong number.")
# else:
#     print(f"{num} is not an Armstrong number.")


# num = input("Enter a number: ")
# length = len(num)
# # print(length)
# sum = sum(int(digit)**length for digit in num)
# # print("Armstrong" if sum == int(num) else "Not Armstrong")
# if sum==int(num):
#     print("armstrong")
# else:
#     print("NOT armstrong")
#
# 153=1+125+27
# 153=153
#
# 25=4+25
# 25=29

# 370=27+343+0

# num = input("Enter a number: ")
# length = len(num)
# sum = sum(int(digit)**length for dig in num)
# print("Armstrong" if sum == int(num) else "Not Armstrong")


# 38.Write a program to check if the given strings are anagram or not
# s1="listen"
# s2="silent"
# if sorted(s1)==sorted(s2):
#     print("yes")
# else:

# def is_anagram(s1, s2):
#     return sorted(s1.lower()) == sorted(s2.lower())
#     print("NO")
# print(is_anagram("listen", "silent"))  # True

# def is_anagram(s1, s2):
#     return sorted(s1.lower()) == sorted(s2.lower())
#
# print(is_anagram("listen", "silent"))  # True


# 39.Write a program to find a maximum of two numbers.
# a=50
# b=20
# c=max(a,b)
# print(c)

# def max_two(a, b):
#     return a if a > b else b

# 40.Write a program to find a minimum of two numbers.
# a=30
# b=78
# c=min(a,b)
# print(c)

# def min_two(a, b):
#     return a if a < b else b

# 41.Write a program to find a maximum of three numbers.
# a=30
# b=33
# c=99
# z=max(a,b,c)
# print(z)

# def max_three(a, b, c):
#     return max(a, b, c)

# 42.Write a program to find a minimum of three numbers.
# a=30
# b=33
# c=99
# z=min(a,b,c)
# print(z)

# def min_three(a, b, c):
#     return min(a, b, c)

# 43.Write a program to find a factorial of a number.
# def factorial(n):
#     return 1 if n == 0 else n * factorial(n-1)
#
# print(factorial(5))  # 120

# 44.Write a program to find GCD of two numbers.

# import math
# print(math.gcd(54, 24))  # 6

# 45.Write a program to print the following pattern.
# 1
# 1 2
# 1 2 3
# # 1 2 3 4
# for i in range(1, 5):
#     for j in range(1, i+1):
#         print(j, end=' ')
#     print()

# 46.Write a Python program to find the largest element in a list.
# numbers = [10, 20, 4, 45, 99]
# print(max(numbers))  # 99

# 47.Write a Python program to count the frequency of each element in a list.

# from collections import Counter
# lst = [1, 2, 2, 3, 3, 3]
# print(Counter(lst))

# 48.Write a Python program to find the common elements between two lists.

# list1 = [1, 2, 3, 4]
# list2 = [3, 4, 5, 6]
# common = set(list1) & set(list2)
# print(list(common))  # [3, 4]

# 49.Write a Python program to find the second largest number in a list.

# numbers = [10, 20, 4, 45, 99]
# numbers.remove(max(numbers))
# print(max(numbers))  # 45

# 50.Write a Python program to remove duplicates from a list.

# lst = [1, 2, 2, 3, 3, 3]
# unique = list(set(lst))
# print(unique)  # [1, 2, 3]

#51.Question: Write a function to check if a number is prime.

# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
#
# # Test
# print(is_prime(17))  # Output: True

#52.Question: Write a function to find the largest element in a list.

# def find_largest(lst):
#     return max(lst)
#
# # Test
# print(find_largest([3, 1, 4, 1, 5, 9, 2]))  # Output: 9

#53.Question: Write a function to count the occurrences of each character in a string.

# from collections import defaultdict
#
# def count_chars(s):
#     counts = defaultdict(int)
#     for char in s:
#         counts[char] += 1
#     return dict(counts)
#
# # Test
# print(count_chars("hello"))  # Output: {'h': 1, 'e': 1, 'l': 2, 'o': 1}

#54.Write a function to merge two sorted lists into one sorted list.

# def merge_sorted_lists(lst1, lst2):
#     return sorted(lst1 + lst2)
#
# # Test
# print(merge_sorted_lists([1, 3, 5], [2, 4, 6]))  # Output: [1, 2, 3, 4, 5, 6]

#55. Given a list of numbers from 1 to n with one missing, find the missing number.

# def find_missing(lst):
#     n = len(lst) + 1
#     expected_sum = n * (n + 1) // 2
#     actual_sum = sum(lst)
#     return expected_sum - actual_sum
#
# # Test
# print(find_missing([1, 2, 4, 5]))  # Output: 3

#56.Write a program that prints numbers from 1 to n. For multiples of 3, print "Fizz"; for multiples of 5, print "Buzz"; for multiples of both, print "FizzBuzz".

# def fizzbuzz(n):
#     for i in range(1, n + 1):
#         if i % 15 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
# # Test
# fizzbuzz(15)