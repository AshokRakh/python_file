import pandas as pd
import duckdb
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.pyplot import xlabel

data=pd.read_csv(r'C:/Users/Ashok/Desktop/data analysis/youtube/data.csv')
#print(data.head())
#A. Find out the top 5 categories with maximum number of videos uploaded.
'''
d1=duckdb.query("select category,count(vid) as t from data group by category order by t desc limit 5").df()

#print(da1)
a=d1["t"].to_numpy()
b=d1["category"].to_numpy()
x=np.array(a)
y=np.array(b)
plt.bar(x,y)
plt.show()

#B. Find out the top 10 rated videos.

da2=duckdb.query("select numberofrate,vid from data order by numberofrate desc limit 10 ").df()
#print(da2)
a=da2["vid"].to_numpy()
b=da2["numberofrate"].to_numpy()
x=np.array(a)
y=np.array(b)
plt.bar(x,y)
plt.show()
'''
#C. Find out the most viewed videos.

da3=duckdb.query("select numberview,vid from data order by numberview desc limit 10").df()

#print(da3)
a=da3["vid"].to_numpy()
b=da3["numberview"].to_numpy()
x=np.array(a)
y=np.array(b)
plt.bar(x,y)
plt.show()
'''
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