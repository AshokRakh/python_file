#** ** ** ** ** ** Datatype operations ** ** ** ** ** ** **
'''
#1.List

L = [10, 20, 30.5, "rakh", 10 + 2j]
L.append("hello")
print(L)
L.insert(1, "ashok")
print(L)
L.remove(30.5)
print(L)
L.extend([10, 20, 30])
print(L)
L = [10, 20]

for i in range(1, 10):
    L.append(i)
print(L)
L = [10, 20, 30, 40]
L.pop()
print(L)
L.pop(1)
print(L)
#** Basic functions on list **

L = [10, 20, 30, 40, 50, 20]
print('min',min(L))
print('max',max(L))
print('sum',sum(L))
print('count',L.count(20))
#** List slicing **
L = [10, 20, 30, 40, 50, 20]
print(L)
print(L[:])
print(L[:2])
print(L[3:])
print(L[::-1])
print(L[1:5])
L = [10, 20, 30]
o = [40, 50]
p = L + o
print(p)
print(L * 2)
o.clear()
print(o)
o = p.copy()
print(o)
#* Tuple operation **
L = (10, 20, 30, 40, 50)
print(L)
print(L[2])
print(L[:])
print(L[:2])
print(L[3:])
print(L[::-1])
print(L[1:5])
#** *set operations ** ** 
k = set([10, 20, 30, "swap", 10 + 2j])
print(k)
j = {10, 200, 300.50, "swap"}
print(j)
j.add(100)
j.remove(200)
j = {10, 20, 300.50, "swap", 100}
f = {100, 200, 300}
k = j.union(f)
print(k)
k = j.intersection(f)
print(k)
k = j.difference(f)
print(k)

'''
#** ** Dictionary ** **
f = {1: 10, 2: 20, 3: 30}
print(f)
print(f[2])
print(list(f.keys()))
print(list(f.values()))
g = {4: 40, 5: 50}
f.update(g)
print(f)
f.pop(2)
print(f)
d = f.popitem()
print(d)