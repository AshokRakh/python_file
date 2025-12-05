import pandas as pd
import duckdb
airlines=pd.read_csv(r"C:\Users\Ashok\Desktop\data analysis\4 Airline Analysis\Air-datasets\airlines.csv")
#print(airlines)

country=pd.read_csv(r"C:\Users\Ashok\Desktop\data analysis\4 Airline Analysis\Air-datasets\airports.csv",encoding='ISO-8859-1')
#print(country)

route=pd.read_csv(r"C:\Users\Ashok\Desktop\data analysis\4 Airline Analysis\Air-datasets\routes.csv")
#print(route)

# A. Find list of Airports operating in the Country India
a=duckdb.query("select ANY_VALUE(country),Airportname from country where country='India' group by Airportname order by Airportname desc limit 10 ")
#print(a)

# B. Find the list of Airlines having zero stops
b=duckdb.query("select a.Numberofstop,b.Name from airlines a,route b where a.id=b.id and Numberofstop=0 order by b.Name desc limit 15")
#print(b)

# C. List of Airlines operating with code share
c=duckdb.query("select ANY_VALUE(a.name),b.Airlinecode from route a,airlines b where a.id=b.id group by b.Airlinecode ")
print(c)

# D. Which country (or) territory having highest Airports
d=duckdb.query("select country,Airportname from country group by country,Airportname order by Airportname desc limit 10")
#print(d)

# E. Find the list of Active Airlines in United state
e=duckdb.query("select name,country,Activestatus from route where country='United States' and Activestatus='Y' order by name desc limit 10")
#print(e)
