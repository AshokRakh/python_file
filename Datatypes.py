#Append
#Append is used to add element in the end of list
l=[100,200,300.50,"swap",10+2j]
l.append("hellow")
print(l)

#Insert
#Insert is used to add element to a particular index
l.insert(1,"exponent")
print(l)

#Remove(200)
#Remove is used to delete element in the list
l.remove(200)
print(l)

#Extend
l.extend([10,20,30])
print(l)

#Multiple record add
l=[10,20]
for i in range(1,10):
    l.append(i)
    print(l)

m=[10,20,40]
m.pop()
print(m)

#Basic function on list
list=[10,20,30,40,50,60]
print(min(list))
print(max(list))
print(sum(list))
print(list.count(20))

#slicing in list
list1=[10,30,59,30]
print(list1[:])
print(list1[:2])
print(list1[3:])
print(list1[::-1])
print(list1[1:3])

list2=[10,20,40]
list3=[40,50]
newlist=list2+list3
print(newlist)
print(list2*2)

#Clear()
list3.clear()
print(list3)

#Copy
list2=list.copy()
print(list2)

##Tuple
#Tuple is immutable in nature
#TUPLE slicing is possible.

##Set
k=set([10,20,30,"swap",10+2j])
print(k)
#or
f={100,200,300}
j={10,20,300,50,"swap"}
print(j)

#Add(110)
j.add(110)
print(j)

#remove(200)
j.remove(20)
print(j)

#Uninon
k=j.union(f)
print(k)

#Intersection
k=j.intersection(f)
print(k)

#Difference
k=j.difference(f)
print(k)


#####DICTIONARY####
f={1:10,2:20,3:30,4:"rani","list":"li"}
print(f)
print(f[2])
print(f.keys())
print(f.values())
g={12:"rani",13:"Udawant"}
f.update(g)
print(f)
f.pop(13)
print(f)
f.popitem()
print(f)