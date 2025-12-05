import numpy as np
#array:-collection of number of elments with same datatype.

#1.single dimesional array:-

a=np.array([10,20,30,40])
print(a)    #  ---10,20,30,40

print(a[0])  #---10

#Note:Indexing allowded in array.
#2.2 dimesnaional array:-

f=np.array([[1,2,3],[4,5,6]])

print(f)

print(f[0])   #-- 1 2 3
print(f[1])   #--- 4 5 6
print(f[1][1])   #----5
print(f[1][2])   #---6
#Note:-Array elements are accessible through indexing.

#3.3 dimensional array:-

g=np.array([[[1,2,3],[4,5,6],[7,8,9]]])
print(g)
print(g.ndim)  #   ----3
print(g[0,0])   #--1 2 3
print(g[0,0,0]) # --1
print(g[0,0,1])  # 2

print(g[0,1])   #---4 5 6

print(g[0,2])   #--7 8 9
print(g[0,2,1])  # ---8
#4.N dimesional array:-
d=np.array([1,2,3,4,5,6,7,8,9],ndmin=10)
print(d)

print(d.ndim)  # ---10

#5.Array slicing:- 
a=np.array([1,2,3,4,5,6,7,8])

print(a)

print(a[:3])  # ---1,2,3,4

print(a[2:])  # ---3,4,5,6,7,8

print(a[2:6])   #---3,4,5,6

#6.append:-
a=np.array([10,20,30])

b=np.append(a,145566)
print(b)
f=np.array([[1,2,3],[4,5,6]])
np.append(f,[7,8,9])
print(f)



