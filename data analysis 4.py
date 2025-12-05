import pandas as pd
import duckdb
import numpy as np
import matplotlib.pyplot as plt
data=pd.read_csv(r"C:\Users\Ashok\Desktop\data analysis\vehicle\Vehicle Sales Data.csv")
#print(data)

#Problems:-
#1)"Which company had the highest export sales in May 2012?"
df1=duckdb.query("select SIAMCompanyCode,ExportSale,Month,Year from data where Month='MAY' and Year=2012 order by ExportSale desc limit 5").df()
print(df1)

a=df1["SIAMCompanyCode"].to_numpy()
b=df1['ExportSale'].to_numpy()
x=np.array(a)
y=np.array(b)
plt.xlabel("SIAMCompanyCode",size=10,color='Red',loc='right')
plt.ylabel("ExportSale",size=10,color="Red",loc="top")
plt.title("SIAMCompanyCode vs ExportSale",size=15,color='Blue',loc="center")
plt.bar(x,y)
plt.show()
'''

#2)"What is the total production quantity of petrol-driven passenger cars (PVPC category) for November 2012?"

aa=duckdb.query("select count(ProductionQty) from data where SIAMFuel='Petrol' and Category='PVPC' and Month='NOV' and Year=2012").df()
print(aa)



#3)"Among SUVs in the UV3 segment, which model had the highest domestic sales in May 2012?"
aa=duckdb.query("select SIAMSegment1,SIAMSegment2,OEMModelName,DomesticSale,Month,Year from data where Month='MAY' and Year=2012 and SIAMSegment1='SUV' and SIAMSegment2='UV3' order by DomesticSale desc limit 5").df()
print(aa)

model_names = aa['OEMModelName'].to_numpy()
domestic_sales = aa['DomesticSale'].to_numpy()
plt.bar(model_names, domestic_sales)

plt.xlabel("OEM Model Name")
plt.ylabel("Domestic Sale")
plt.title("Domestic Sales of SUV UV3 Models (May 2012)")
plt.show()


#4)"Can you provide the percentage change in production quantity for the OUTLANDER model between May 2012 and November 2012?"

duckdb.query("create table may_result as select count(ProductionQty) as m from data where OEMModelName='OUTLANDER' and Month='MAY' and Year=2012")

duckdb.query("create table nov_result as select count(ProductionQty) as n from data where OEMModelName='OUTLANDER' and Month='NOV' and Year=2012")

d1=duckdb.query("select ((a.m-b.n)/b.n)*100 from may_result a,nov_result b where 1=1").df()

#print(d1)
#5)"What was the total production quantity of all vehicles in the month of May 2012?"

aa=duckdb.query("select OEMModelName,count(ProductionQty) from data where  Month='MAY' and Year=2012 group by OEMModelName;").df()
#print(aa)

#6.Compare Category name wise sales.

aa=duckdb.query("select Category,count(DomesticSale),count(ExportSale) from data group by Category;").df()
#print(aa)

#7.Which SIAM Company Code sales is lowest and highest.

aa=duckdb.query("select SIAMCompanyCode,count(DomesticSale) as t from data group by SIAMCompanyCode order by t desc limit 1;").df()
#print(aa)

aa=duckdb.query("select SIAMCompanyCode,count(DomesticSale) as t from data group by SIAMCompanyCode order by t asc limit 1;").df()
#print(aa)

#or

#aa=duckdb.query("select SIAMCompanyCode,min(DomesticSale) ,max(DomesticSale) from data group by SIAMCompanyCode;").df()
#print(aa)

#8.Let me know yearly domestic sale, export sales & production qty.

aa=duckdb.query("select Year,count(DomesticSale),count(ExportSale),count(ProductionQty) from data group by Year;").df()
#print(aa)

#9.Let me know SIAM Fuel total vehicle counts.

aa=duckdb.query("select SIAMFuel,count(VehicleCode) from data group by SIAMFuel;").df()
#print(aa)

#10.Give me Comparison of domestic sales Month wise (Yearly) like Nov-19 2lac, Nov-20 5 lac, Nov-21 6lac, etc. Same follow this for export sales & production qty.4.

aa=duckdb.query("select Month,Year,count(DomesticSale),count(ExportSale),count(ProductionQty) from data group by Year,Month;").df()
print(aa)
'''