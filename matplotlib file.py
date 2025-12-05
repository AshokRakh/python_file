import matplotlib.pyplot as plt
import numpy
#1.matplotlib is used to visulize data in the form of line chart,barc chart ,histogram.
#1.Line chart :-


a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.plot(a,b)
#plt.show()

#2.Dotted draw:
a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.plot(a,b,"o")
#plt.show()

#3.Grpah configuration:-

font1={"family":"serif","color":"red","size":30}
font2={"family":"serif","color":"blue","size":20}

a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.plot(a,b,"o")
plt.xlabel("sales data",font1,loc="right")
plt.ylabel("count of data",font1,loc="top")
plt.title("sales vs count ",font2,loc="left")
#plt.show()


#4.grid configuration:-

font1={"family":"serif","color":"red","size":30}
font2={"family":"serif","color":"blue","size":20}

a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.plot(a,b,"o")
plt.xlabel("sales data",font1,loc="right")
plt.ylabel("count of data",font1,loc="top")
plt.title("sales vs count ",font2,loc="left")
plt.grid(axis="x",color="red",linewidth=1.5)
#plt.show()

#5.Subplot:
a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.subplot(2,1,1)
plt.title("first graph")
plt.plot(a,b)

x=numpy.array([1,2,3,4])
y=numpy.array([6,7,8,9])
plt.subplot(2,1,2)
plt.title("second  graph")
plt.plot(x,y)
#plt.show()

#6.Bar chart:-
a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.bar(a,b)
#plt.show()
#or
a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.barh(a,b)
#plt.show()

#or

a=numpy.array([1,2,3,4])
b=numpy.array([6,7,8,9])
plt.bar(a,b,color="red",width=1.0)
#plt.show()


bars=plt.bar([1,2,3,4],[5,6,7,8])
bars[0].set_color("red")
bars[1].set_color("green")
bars[2].set_color("yellow")
bars[3].set_color("blue")
#plt.show()

#6.Histogram:
a=numpy.array([1,2,3,4,3,3,4,4,5,6,7,6,2,2,2,2])
plt.hist(a)
#plt.show()


'''

Visulization on actual data:-


import pandas
import duckdb
import numpy as np
import matplotlib.pyplot as plt


data=pandas.read_csv(r"D:\PYTHON\YOUTUBE\data.csv")

d1=duckdb.query("select category,count(vid) as t from data group by category order by t desc limit 5 ").df()

a=d1["t"].to_numpy()
b=d1["category"].to_numpy()

x=np.array(a)
y=np.array(b)
plt.subplot(1,2,1)
plt.bar(y,x,color="red",linewidth=2.5)

d2=duckdb.query("select vid,ratting from data order by ratting desc limit 5").df()
g=d2["vid"].to_numpy()
h=d2["ratting"].to_numpy()
plt.subplot(1,2,2)
plt.bar(g,h)
plt.show()
'''