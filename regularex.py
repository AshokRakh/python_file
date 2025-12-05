# # Regular Expressions in Python: A Comprehensive Guide
# #Regular expressions (regex) are powerful tools for pattern matching and text manipulation.
# # Python's `re` module provides full support for Perl-like regular expressions.
#****************regular expression************

import re
# #findout ai?
#
# #1.Findall:-
a=('Regular expressions (regex) 1, are sequences '
   'of characters that define a search pattern')
# s="the rain in india"

#data=re.findall("are",s)
#print(data)
#2.
# import re
# s="the rain in india"
#
# data=re.findall("wow",s)
# print(data)
#
# #output --empty list
#
#
#
# #3.search:-
#
#
#
# import re
#a="the rain in india"

# data=re.search("\s",a)
# print(data)
# if data:
#         print("we have data available")

# #output
# #we have data available
#
#
#
# #4.start with
#
# import re
#
#a="the rain in india"

# data=re.search("pattern$",a)
# print(data)
#
#
# #5.ends with
#
#
#
# import re
#
# a="the rain in india"
#
# data=re.search("india$",a)
# print(data)
#
#
# #6. 	starts and ends
#
#
# import re
#
# a="the rain in india"
#
# data=re.search("^Regular.*pattern$",a)
# print(data)

# #7.
#
# import re
# s="the rain in India"
# data=re.search(r"\bI\w+",s)
# print(data.group())
#
# print(data.span())
#
# print(data.string)
#
#
# #8.split
#
# import re
# a="the rain in india"
# data=re.split("/s",a)
# print(data)
#
# #9. split in 2:
#
# import re
# a="the rain in india"
# data=re.split("\s",a,2)
# print(data)
#
#
# #10.sub:-
#
# import re
# a="the rain in india"
# data=re.sub("\s",".",a)
# print(data)
#
# #11. sub in 2
#
#
# import re
# a="the rain in india"
# data=re.sub("\s",".",a,4)
# print(data)


# ### 1. re.match()
# # Checks for a match only at the beginning of the string.
#
# import re
# result = re.match(r'Hello', 'Hello world')
# print(result.group() if result else "No match")

# ### 2. re.search()
# #Scans through the string looking for any location where the pattern matches.
#
# result = re.search(r'world', 'Hello world')
# print(result.group() if result else "No match")
#
# ### 3. re.findall()
# #Returns all non-overlapping matches of pattern in string as a list.
#
#
# matches = re.findall(r'\d+', 3 apples, 2 ,oranges, 5 bananas')
# print(matches)  # Output: ['3', '2', '5']
#
#
# ### 4. re.finditer()
# #Returns an iterator yielding match objects for all matches.
#

# for match in re.finditer(r'\d+', '3 apples, 2 oranges, 5 bananas'):
#     print(match.group(), match.span())
# ### 5. re.sub()
# #Replaces occurrences of the pattern in string with a replacement string.
#
#
# text = re.sub(r'\d+', 'Y', '3 apples, 2 oranges, 5 bananas')
# print(text)  # Output: "X apples, X oranges, X bananas"
#
# ### 6. re.split()
# # Splits string by the occurrences of pattern.
#
#
# parts = re.split(r'\W+', 'Hello, world! How are you?')
# print(parts)  # Output: ['Hello', 'world', 'How', 'are', 'you', '']


# ### 7. re.compile()
# pattern = re.compile(r'\d+')
# matches = pattern.findall('3 apples, 2 oranges, 5 bananas')
# print(matches)

## Pattern Syntax

### Common Metacharacters
# - `.` - Matches any character except newline
# - `^` - Matches start of string
# - `$` - Matches end of string
# - `*` - 0 or more repetitions
# - `+` - 1 or more repetitions
# - `?` - 0 or 1 repetition
# - `{m}` - Exactly m repetitions
# - `{m,n}` - Between m and n repetitions
# - `[]` - Character set (e.g., `[a-z]`)
# - `|` - OR operator
# - `()` - Grouping

### Special Sequences
# - `\d` - Digit [0-9]
# - `\D` - Non-digit [^0-9]
# - `\s` - Whitespace
# - `\S` - Non-whitespace
# - `\w` - Word character [a-zA-Z0-9_]
# - `\W` - Non-word character


# ### 1. Email Validation
# import re
#Akitasakpal123@gmail.com
# def validate_email(email):
#     pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
#     return bool(re.match(pattern, email))
# #
# emails = ["test@example.com", "invalid.email", "another.test@sub.domain.com"]
# for email in emails:
#     print(f"{email}: {'Valid' if validate_email(email) else 'Invalid'}")

#
### 2. Password Strength Checker

def check_password_strength(password):
    if len(password) < 8:
        return "Weak: Password too short"
    if not re.search(r'[A-Z]', password):
        return "Weak: No uppercase letters"
    if not re.search(r'[a-z]', password):
        return "Weak: No lowercase letters"
    if not re.search(r'[0-9]', password):
        return "Weak: No numbers"
    if not re.search(r'[^A-Za-z0-9]', password):
        return "Weak: No special characters"
    return "Strong password"

print(check_password_strength("Password123@"))




