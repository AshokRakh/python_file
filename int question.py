import calendar
from datetime import date

# 1. Write a python program to convert temperature from Fahrenheit to Celsius degrees.
def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5/9
    return celsius
print(fahrenheit_to_celsius(43))

# 2. Write a python program that reads a number in inches and converts it to meters.
def inches_to_meters(inches):
    meters = inches * 0.0254
    return meters

# 3. Write a python program to convert minutes into years and days.
def minutes_to_years_days(minutes):
    """Converts minutes into years and days."""
    minutes_in_year = 60 * 24 * 365.25  # Considering leap years
    years = minutes // minutes_in_year
    remaining_minutes = minutes % minutes_in_year
    days = remaining_minutes // (60 * 24)
    return int(years), int(days)

# 4. Problem statement: Username and password check
def login():
    """Checks username and password for login."""
    username = input("Enter username: ")
    password = input("Enter password: ")
    if username == "swap" and password == "1234":
        print("Login successfully")
    else:
        print("Login failed")

# 5. Write a Python program to count the number of even and odd numbers in a series of numbers
def count_even_odd(numbers):
    """Counts the number of even and odd numbers in a list."""
    even_count = 0
    odd_count = 0
    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count

# 6. Write a Python program to get the Fibonacci series between 0 and 50.
def fibonacci_up_to_50():
    """Generates Fibonacci series up to 50."""
    a, b = 0, 1
    fibonacci_series = []
    while a <= 50:
        fibonacci_series.append(a)
        a, b = b, a + b
    return fibonacci_series

# 7. Write a Python program that checks whether a specified value is contained within a group of values.
def is_value_in_group(value, group):
    """Checks if a value is present in a group (list, tuple, set)."""
    return value in group

# 8. Write a Python program that will accept the base and height of a triangle and compute its area.
def triangle_area(base, height):
    """Calculates the area of a triangle."""
    area = 0.5 * base * height
    return area

# 9. Write down function to find out whether given no is even and odd?
def check_even_odd(num):
    """Checks if a number is even or odd."""
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# 10. Write down function to swap two values?
def swap_values(a, b):
    """Swaps two values."""
    return b, a

# 11. Write function to find out whether given no is divisible by 3, 5 and 7?
def check_divisibility(num):
    """Checks if a number is divisible by 3, 5, and 7."""
    divisible_by = []
    if num % 3 == 0:
        divisible_by.append(3)
    if num % 5 == 0:
        divisible_by.append(5)
    if num % 7 == 0:
        divisible_by.append(7)

    if divisible_by:
        return f"Divisible by: {', '.join(map(str, divisible_by))}"
    else:
        return "Not divisible by 3, 5, or 7"

# 12. Write a Python program to construct the following pattern, using a nested for loop.
def print_star_pattern(rows):
    """Prints a right-angled triangle star pattern."""
    for i in range(1, rows + 1):
        print("* " * i)

# 13. Write a Python program that accepts a word from the user and reverses it.
def reverse_string():
    """Accepts a word and prints its reverse."""
    word = input("Enter a word: ")
    reversed_word = word[::-1]
    print("Reversed word:", reversed_word)

# 14. Write a Python program that calculates the area of a circle based on the radius entered by the user.
import math
def circle_area():
    """Calculates the area of a circle."""
    radius = float(input("Enter the radius of the circle: "))
    area = math.pi * radius**2
    print("Area of the circle:", area)

# 15. Write a Python program that accepts the user's first and last name and prints them in reverse order with a space between them
def reverse_name():
    """Accepts first and last name and prints them in reverse order."""
    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")
    print(last_name, first_name)

# 16. Write a Python program that accepts a sequence of comma-separated numbers from the user and generates a list and a tuple of those numbers.
def comma_separated_to_list_tuple():
    """Accepts comma-separated numbers and creates a list and tuple."""
    input_str = input("Enter comma-separated numbers: ")
    numbers_list = input_str.split(',')
    numbers_tuple = tuple(numbers_list)
    print("List:", numbers_list)
    print("Tuple:", numbers_tuple)

# 17. Write a Python program that accepts a filename from the user and prints the extension of the file.
def get_file_extension():
    """Accepts a filename and prints its extension."""
    filename = input("Enter a filename: ")
    parts = filename.split('.')
    if len(parts) > 1:
        print("The extension of the file is:", parts[-1])
    else:
        print("No extension found.")

# 18. Write a Python program to display the first and last colors from the following list.
def display_first_last_color(color_list):
    """Displays the first and last colors from a list."""
    if color_list:
        print("First color:", color_list[0])
        print("Last color:", color_list[-1])
    else:
        print("The list is empty.")

# 19. Write a Python program to display the examination schedule. (extract the date from exam_st_date).
def display_exam_schedule(exam_st_date):
    """Displays the examination schedule from a date tuple."""
    print("The examination will start from : {} / {} / {}".format(*exam_st_date))

# 20. Write a Python program that accepts an integer (n) and computes the value of n+nn+nnn.
def compute_n_nn_nnn():
    """Accepts an integer and computes n + nn + nnn."""
    n_str = input("Enter an integer: ")
    n = int(n_str)
    nn = int(n_str + n_str)
    nnn = int(n_str + n_str + n_str)
    result = n + nn + nnn
    print("The value of n+nn+nnn is:", result)

# 21. Write a Python program that prints the calendar for a given month and year.
def print_calendar():
    """Prints the calendar for a given month and year."""
    year = int(input("Enter the year: "))
    month = int(input("Enter the month (1-12): "))
    print(calendar.month(year, month))

# 22. Write a Python program to calculate the number of days between two dates.
def days_between_dates(date1, date2):
    """Calculates the number of days between two date tuples (year, month, day)."""
    d1 = date(*date1)
    d2 = date(*date2)
    delta = d2 - d1
    return delta.days

# 23. Write a Python program to get the volume of a sphere with radius six.
def sphere_volume(radius):
    """Calculates the volume of a sphere."""
    volume = (4/3) * math.pi * radius**3
    return volume

# 24. Write a Python program to calculate the difference between a given number and 17. If the number is greater than 17, return twice the absolute difference.
def difference_from_17(num):
    """Calculates the difference from 17, and doubles it if the number is greater."""
    if num > 17:
        return 2 * abs(num - 17)
    else:
        return 17 - num

# 25. Write a Python program to test whether a number is within 100 of 1000 or 2000.
def is_within_100(num):
    """Checks if a number is within 100 of 1000 or 2000."""
    return (abs(num - 1000) <= 100) or (abs(num - 2000) <= 100)

# 26. Write a Python program to sum three given integers. However, if two values are equal, the sum will be zero.
def sum_three_integers(a, b, c):
    """Sums three integers, returns 0 if two are equal."""
    if a == b or b == c or a == c:
        return 0
    else:
        return a + b + c

# 27. Write a Python function to multiply all the numbers in a list.
def multiply_list(numbers):
    """Multiplies all the numbers in a list."""
    result = 1
    for num in numbers:
        result *= num
    return result

# 28. Write a Python program to reverse a string.
def reverse_a_string(s):
    """Reverses a given string."""
    return s[::-1]

# 29. Write a Python function to check whether a number falls within a given range
def is_in_range(num, start, end):
    """Checks if a number falls within a given range (inclusive)."""
    return start <= num <= end

# 30. Write a Python function to find the maximum of three numbers.
def max_of_three(a, b, c):
    """Finds the maximum of three numbers."""
    return max(a, b, c)

# 31. Write a Python program to sum two integers. However, if the sum is between 15 and 20 it will return 20.
def sum_two_special(a, b):
    """Sums two integers, returns 20 if the sum is between 15 and 20."""
    total = a + b
    if 15 <= total <= 20:
        return 20
    else:
        return total

# 32. Write a Python program that checks whether a string represents an integer or not.
def is_integer_string(s):
    """Checks if a string can be converted to an integer."""
    try:
        int(s)
        return True
    except ValueError:
        return False

# 33. Write a Python program that reads two integers representing a month and day and prints the season for that month and day.
def get_season(month, day):
    """Determines the season based on month and day."""
    if month in [12, 1, 2]:
        season = "Winter"
    elif month in [3, 4, 5]:
        season = "Spring"
    elif month in [6, 7, 8]:
        season = "Summer"
    elif month in [9, 10, 11]:
        season = "Autumn"
    else:
        return "Invalid month"

    if month == 3 and day > 20:
        season = "Spring"
    elif month == 6 and day > 20:
        season = "Summer"
    elif month == 9 and day > 22:
        season = "Autumn"
    elif month == 12 and day > 20:
        season = "Winter"
    elif month == 1 and day > 31 or month == 2 and day > 29 or \
         month == 3 and day > 31 or month == 4 and day > 30 or \
         month == 5 and day > 31 or month == 6 and day > 30 or \
         month == 7 and day > 31 or month == 8 and day > 31 or \
         month == 9 and day > 30 or month == 10 and day > 31 or \
         month == 11 and day > 30 or month == 12 and day > 31:
        return "Invalid day for the given month"

    return "Season is " + season

# 34. Write a Python program to find the median of three values.
def median_of_three(a, b, c):
    """Finds the median of three values."""
    numbers = sorted([a, b, c])
    return float(numbers[1])

# 35. Write a program to find the given number is positive or negative
def check_positive_negative(num):
    """Checks if a number is positive or negative."""
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

# 36. Write a program to check if the given number is palindrome or not.
def is_palindrome(num):
    """Checks if a number is a palindrome."""
    num_str = str(num)
    return num_str == num_str[::-1]

# 37. Write a program to check if the given number is Armstrong or not.
def is_armstrong(num):
    """Checks if a number is an Armstrong number."""
    num_str = str(num)
    n = len(num_str)
    sum_of_powers = sum(int(digit)**n for digit in num_str)
    return num == sum_of_powers

# 38. Write a program to check if the given strings are anagram or not
def are_anagrams(str1, str2):
    """Checks if two strings are anagrams."""
    return sorted(str1.lower()) == sorted(str2.lower())

# 39. Write a program to find a maximum of two numbers.
def max_of_two(a, b):
    """Finds the maximum of two numbers."""
    return max(a, b)

# 40. Write a program to find a minimum of two numbers.
def min_of_two(a, b):
    """Finds the minimum of two numbers."""
    return min(a, b)

# 41. Write a program to find a maximum of three numbers.
# (Same as function in #30)

# 42. Write a program to find a minimum of three numbers.
def min_of_three(a, b, c):
    """Finds the minimum of three numbers."""
    return min(a, b, c)

# 43. Write a program to find a factorial of a number.
def factorial(n):
    """Calculates the factorial of a non-negative integer."""
    if n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

# 44. Write a program to find GCD of two numbers.
def gcd(a, b):
    """Calculates the Greatest Common Divisor (GCD) of two numbers using the Euclidean algorithm."""
    while b:
        a, b = b, a % b
    return a

# 45. Write a program to print the following pattern.
def print_number_pattern(rows):
    """Prints a right-angled triangle number pattern."""
    for i in range(1, rows + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()

# 46. Write a Python program to find the largest element in a list.
def find_largest(lst):
    """Finds the largest element in a list."""
    if lst:
        return max(lst)
    else:
        return None

# 47. Write a Python program to count the frequency of each element in a list.
def count_frequency(lst):
    """Counts the frequency of each element in a list."""
    frequency = {}
    for item in lst:
        frequency[item] = frequency.get(item, 0) + 1
    return frequency

# 48. Write a Python program to find the common elements between two lists.
def find_common_elements(list1, list2):
    """Finds the common elements between two lists."""
    return list(set)