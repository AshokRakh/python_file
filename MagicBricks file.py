import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

df=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\MagicBricks\MagicBricks.csv')
#print(df)
#print(df.head())
#print(df.tail())
#print(df.info())
#print(df.shape)
#print(df.isnull().sum())
df['Per_Sqft'] = df['Per_Sqft'].fillna(df['Price']/df['Area'])
df.fillna({'Parking': df['Parking'].mode()[0]}, inplace=True)
df.fillna({'Bathroom': df['Bathroom'].mode()[0]}, inplace=True)
df.fillna({'Furnishing': df['Furnishing'].mode()[0]}, inplace=True)
df.fillna({'Type': df['Type'].mode()[0]}, inplace=True)
#print(df.isnull().sum())
#print(df.dtypes)
df[['Parking', 'Bathroom']].astype('int64')
#print(df)
#print(df.nunique())
#print(df['Area'].value_counts(),'\n', df['BHK'].value_counts(),'\n', df['Bathroom'].value_counts())
df['Area_Yards'] = df['Area']/9
df['Locality'].unique()
def grp_local(locality):
    locality = locality.lower() # avoid case sensitive
    if 'rohini' in locality:
        return 'Rohini Sector'
    elif 'dwarka' in locality:
        return 'Dwarka Sector'
    elif 'shahdara' in locality:
        return 'Shahdara'
    elif 'vasant' in locality:
        return 'Vasant Kunj'
    elif 'paschim' in locality:
        return 'Paschim Vihar'
    elif 'alaknanda' in locality:
        return 'Alaknanda'
    elif 'vasundhar' in locality:
        return 'Vasundhara Enclave'
    elif 'punjabi' in locality:
         return 'Punjabi Bagh'
    elif 'kalkaji' in locality:
        return 'Kalkaji'
    elif 'lajpat' in locality:
        return 'Lajpat Nagar'
    else:
        return 'Other'
df['Locality'] = df['Locality'].apply(grp_local)
df['Locality'].value_counts()
from scipy import stats
# Z score
z = np.abs(stats.zscore(df[df.dtypes[df.dtypes != 'object'].index]))
# Removing outliers
df = df[(z < 3).all(axis=1)]
df.describe()
#print(df)
#sns.histplot(x = df['Area_Yards'], kde = True, bins = 50).set_title('Area in Yards')
#sns.countplot(x = 'BHK', data = df).set_title('BHK')
#sns.countplot(x = 'Bathroom', data = df).set_title('Bathroom')
#sns.countplot(x='Furnishing',data=df).set_title('Furnishing')

#sns.countplot(x = 'Locality', data = df).set_title('Locality')
#plt.xticks(rotation = 90)
#sns.countplot(x = 'Parking', data = df).set_title('Parking')
#sns.countplot(x = 'Status', data = df).set_title('Status of the Property')
#sns.countplot(x='Transaction', data=df).set_title('Transaction Type')
#sns.countplot(x='Type',data=df).set_title('Type of House')
#sns.scatterplot(x = 'Area_Yards', y = 'Price', data = df)
sns.boxplot(x = 'BHK', y = 'Price', data = df).set_title('BHK vs Price')
#sns.boxplot(x = 'Bathroom', y = 'Price', data = df).set_title('Bathroom vs Price')
#sns.boxplot(x = 'Parking', y = 'Price', data = df).set_title('Parking vs Price')
plt.show()