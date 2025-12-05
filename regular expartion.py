#****************regular expression************

import re

s="the rain in india"

#findout ai?

#1.Findall:-

s="the rain in india"

data=re.findall("ai",s)
print('find ai',data)
#output:-
#[ai]
#2
import re
s="the rain in india"
data=re.findall("wow",s)
print(data)
#output --empty list
#3.search:-
import re
a="the rain in india"
data=re.search("/s",a)
print(data)

if data:
        print("we have data available")
#output we have data available
#4.start with
import re
a="the rain in india"
data=re.search("^the",a)
print(data)
#5.ends with
import re
a="the rain in india"
data=re.search("india$",a)
print(data)
#6.starts and ends
import re
a="the rain in india"
data=re.search("^the.*india$",a)
print(data)
#7.
import re
s="the rain in India"
data=re.search(r"\bI\w+",s)
print(data.group())
print(data.span())
print(data.string)
#8.split
import re
a="the rain in india"
data=re.split("/s",a)
print(data)
#9. split in 2:
import re
a="the rain in india"
data=re.split("\s",a,2)
print(data)
#10.sub:-
import re
a="the rain in india"
data=re.sub("\s","9",a)
print(data)

#11. sub in 2
import re
a="the rain in india"
data=re.sub("\s","9",a,2)
print(data)
#Problem statement
#1.write down Python program Matches a string that has an 'a' followed by anything, ending in 'b'
#2.write down python program Replace all occurrences of space, comma, or dot with a colon





