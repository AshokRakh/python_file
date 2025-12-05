import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
data=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\country\country.csv')
#print(data)

import duckdb

#Problem Statement - Country Project

#A.Count Number of countries based on landmass.
d1 = duckdb.query("select count(name),landmass from data group by landmass").df()
print(d1)

#B.Find out top 5 country with Sum of bars and stripes in a flag.
d2 = duckdb.query("select name, bars + stripes from data order by bars + stripes desc limit 5").df()
#print(d2)

#C.Count of countries with icon.
#d3 = duckdb.query("select count(name),icon from data where icon=1").df()
d3 = duckdb.query("select count(name), ANY_VALUE(icon) from data where icon = 1").df()
#print(d3)

#D.Count of countries which have same top left and botright color in flag.botright

#d4 = duckdb.query("select count(name),topleft,botright from data where topleft=botright").df()
#d4 = duckdb.query("select count(name), topleft, botright from data where topleft = botright group by topleft, botright").df()
#print(d4)

#E.Count number of countries based on zone.
d5 = duckdb.query("select count(name),zone from data group by zone ").df()
#print(d5)
#F.Find out largest county in terms of area in NE zone.

d5 = duckdb.query("select name,max(area),zone from data where zone=1 group by zone,name").df()
#print(d5)

#"select name,area,zone from data where zone=1 order by area desc limit 1"
#G.Find out least populated country in South America landmass.
aa=duckdb.query("select min(population),name,landmass from data where landmass=2 group by name,landmass").df()
#print(aa)

#H.Find out largest speaking language among all countries.

az=duckdb.query("select language,count(name) from data group by language order by count(name) desc limit 1 ").df()
#print(az)
#I.Find most common color among flags from all countries.

ax=duckdb.query("select count(*) from data where black=1").df()
#print(ax)
ax=duckdb.query("select count(*) from data where red=1").df()
#print(ax)
ax=duckdb.query("select count(*) from data where blue=1").df()
#print(ax)
#J.Sum of all circles present in all country flags.

#zz=duckdb.query("select sum(circles),name from data group by name").df()
zz = duckdb.query("select  name from data group by name").df()
print(zz)

#K.Count of countries which have both icon and text in flag.
ss=duckdb.query("select count(name) from data where icon=1 and text=1 ").df()
#print(ss)
