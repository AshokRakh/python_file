print('hello world')

##numric data types
# int data type
print('int')
a = 12
print(a)
b = 1234
print(b)

##float
print('float')
a = 12.12
print(a)
s = 232.234
print(s)

## complex no
print('complex')
aa = 12 + 2j
print(aa)

##string data types

##string are sequence of characters enclosed withen either single quotes (' ') and double duotes (" ")

# indexing in allowed in string
print('str')

a = 'hello world'
print(a)
b = "hello world"
print(b)

print(a[2])
print(b[6])
print(b[:7])
print(b[3:])
# concatnet in string
print(a + ' ' + b)

# list data types

# list is collectin of number of element with diffrent data types is known as list
# list are denoted by []
# list are mutable in nature
print('list')
A = [100, 200, 12.12, 123.123, 'ashok', 12 + 13j]
print(A)
# indexing allowed by list

print(A[2])
print(A[2], A[4])
print(A[2:])
print(A[4][2])
A.append('rakh')
print('append =', A)
A.insert(3, 'ASHOK')
print('insert=', A)

A.remove('ashok')
print('remove=', A)

# tuple data types

# collectin of number of element with diffrent data types is known as tuple
# tuple are denoted by ()
# tuple are inmutable in nature
# tuple is not add remove insert element from tuple
print('tuple')
aa = (100, 1200, 123.23, 123.234, 'ashok', 'rakh', 10 + 2j)
print(aa)
# indexing are allowed in tuple
print(aa[3])
print(aa[2], aa[4])
print(aa[4][4])
print(aa[3:])

# SET data types
# collectin of number of element with diffrent data types is known as set
# set are denoted by set()
# set are mutable in nature
# set can add remove insert element from set
# duplicate are not alloweded in set
# indexing not alloweded in set
print('set')
ss = set([100, 1234, 100, 1234, 12.234, 234.345, 'ashok', 12 + 22j])
print(ss)  # {100, 234.345, 12.234, (12+22j), 1234, 'ashok'} duplicate not allowed
# print(ss[2]) #indexing not aloowed in set
ss.add('rakh')  # add set is randamlly
print(ss)
ss.remove(100)
print(ss)

# dictionary :-
# Map - collectin of number of element with diffrent data types is known as dictionary
# dictionary are denoted by {}
# maps are seprated by comma
# dict elements are accessible through KEY only
print('dictionry')
AA = {1: 12, 2: 23, 3: 34, 4: 45, 5: 56}  # map1=1:12 map2 2:23 ...
print(AA)
print(AA[3])
print(AA[3], AA[4])

AB = {'a': 'ashok', 'b': 'rakh', 'c': 'pushkar'}
print(AB)
print(AB['c'])

for i in AB.keys():
    print(i)  # print only key

for i in AB.values():
    print(i)  # print only values

SS = {1: [1, 2, 3, 4], 2: [11, 22, 33, 44], 3: [12, 23, 34, 45]}
print(SS)
print(SS[2])
print(SS[3][2])

print('boolen')
# Boolen
a = True
b = False
print(type(a))
print(id(a))

z = 'Ashok'
print(z)
for a in z:
    print(a)


















































