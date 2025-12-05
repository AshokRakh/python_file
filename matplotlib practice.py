import pandas as pd
import duckdb
import numpy as np
import matplotlib.pyplot as plt
data=pd.read_csv(r"C:\Users\Ashok\Desktop\data analysis\vehicle\Vehicle Sales Data.csv")
#print(data)
'''
#1)"Which company had the highest export sales in May 2012?"
df1=duckdb.query("select SIAMCompanyCode,ExportSale,Month,Year from data where Month='MAY' and Year=2012 order by ExportSale desc limit 5").df()
print(df1)

a=df1["Month"].to_numpy()
b=df1['Year'].to_numpy()
x=np.array(a)
y=np.array(b)
plt.xlabel("SIAMCompanyCode",size=10,color='Red',loc='right')
plt.ylabel("ExportSale",size=10,color="Red",loc="top")
plt.title("SIAMCompanyCode vs ExportSale",size=15,color='Blue',loc="center")
plt.bar(x,y)
plt.show()

##2)"What is the total production quantity of petrol-driven passenger cars (PVPC category) for November 2012?"
df2=duckdb.query("select count(ProductionQty) ,Category from data group by Category having Category='PVPC'").df()
# print(df2)
b=df2["count(ProductionQty)"].to_numpy()
a=df2["Category"].to_numpy()
x=np.array(a)
y=np.array(b)
plt.ylabel("sum(ProductionQty)",size=10,color="red",loc="top")
plt.xlabel("category",size=10,color="red",loc="right")
plt.title("PrductionQty vs Category",size=20,color="orange",loc="center")
#plt.plot(x,y,"o")
plt.bar(x,y)
plt.show()

##3)"Among SUVs in the UV3 segment, which model had the highest domestic sales in May 2012?"
df3=duckdb.query("select OEMModelName ,DomesticSale from data where SIAMSegment1='SUV' and SIAMSegment2='UV3' "
                 "and Month='MAY'	and Year=2012 order by DomesticSale desc limit 5").df()
print(df3)
a=df3["OEMModelName"].to_numpy()
b=df3["DomesticSale"].to_numpy()
x=np.array(a)
y=np.array(b)
plt.xlabel("OEMModelName",size=10,color="red",loc="center")
plt.ylabel("DomesticSale",size=10,color="red",loc="center")
plt.title("OEMModelName vs DomesticSale",size=20,color="orange",loc='center')
#plt.plot(x,y,"o")
plt.bar(x,y)
plt.show()

##5)"What was the total production quantity of all vehicles in the month of May 2012?"
df4=duckdb.query("select count(ProductionQty),SIAMCompanyCode from data group by SIAMCompanyCode order by count(ProductionQty) desc limit 3 ").df()
# print(df4)
b=df4["count(ProductionQty)"].to_numpy()
a=df4["SIAMCompanyCode"].to_numpy()
x=np.array(a)
y=np.array(b)
plt.ylabel("sum(ProductionQty)",size=10,color="red",loc="top")
plt.xlabel("SIAMCompanyCode",size=10,color="red",loc="right")
plt.title("productionQty vs SIAMCompanyCode",size=15,color="green",loc="center")
#plt.plot(x,y,"o")
plt.bar(x,y)
plt.show()
'''
#6.Compare Category name wise sales.
df5=duckdb.query("select Category,count(DomesticSale) from data group by Category order by count(DomesticSale) desc limit 5").df()
#print(df5)

a=df5["Category"].to_numpy()
b=df5["count(DomesticSale)"].to_numpy()
x=np.array(b)
y=np.array(a)
plt.xlabel("Category",size=10,color='Orange',loc="right")
plt.ylabel("count(DomesticSale)",size=10,color="orange",loc="top")
plt.title("category vs DomesticSale",size=10,color="pink",loc="right")
#plt.plot(x,y,"o")
plt.bar(x,y)
plt.show()

#
# x=np.array(a2)
# y=np.array(b2)
# plt.xlabel("SIAMCompanyCode",size=10,color="red",loc="right")
# plt.ylabel("Domestic_sales",size=10,color="red",loc="top")
# plt.subplot(2,1,2)
# plt.title("Lowest_Sale",size=15,color="pink",loc="center")
# plt.plot(x,y,"o")
# plt.show()

