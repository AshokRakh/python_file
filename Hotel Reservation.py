import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\Hotel Reservation\Hotel Reservations.csv')
df.drop(['Booking_ID'], axis=1, inplace=True)
df['date of arrival'] = df['arrival_year'].astype(str) + '/' + df['arrival_month'].astype(str)+'/'+df['arrival_date'].astype(str)
#print(df)
df['date of arrival'] = pd.to_datetime(df['date of arrival'],format='mixed',errors="coerce")
df.drop(columns=['arrival_date', 'arrival_month', 'arrival_year'], inplace=True)
#print(df)
#a=df.isnull().sum()
df.dropna(inplace=True)
df.reset_index()
#a=df.dtypes
#a= df.nunique()
#a= df.describe()
df.replace({'avg_price_per_room': {0: df['avg_price_per_room'].mean()}}, inplace=True)
df.drop(df[df['no_of_adults'] == 0].index, inplace=True)
'''
fig, ax = plt.subplots(1,2,figsize=(15,5))
sns.countplot( x = 'no_of_adults', data = df, ax=ax[0]).set_title('Number of Adult')
sns.countplot( x = 'no_of_children', data = df, ax=ax[1]).set_title('Number of Childerns')

fig, ax = plt.subplots(2,2,figsize=(20,10))
#year of arrival
ax[0,0].pie(df['date of arrival'].dt.year.value_counts(), labels = [2018,2017])
ax[0,0].set_title('Year of arrival')
#month of arrival
sns.histplot(x = df['date of arrival'].dt.month, ax=ax[0,1], bins=12, hue = df['date of arrival']).set_title("Month of arrival")
#day of arrival
sns.histplot(x = df['date of arrival'].dt.day, ax=ax[1,0], bins=31, hue = df['date of arrival']).set_title("Day of arrival")
plt.show()
'''


# Dropping the identifier column
df.drop(['Booking_ID'], axis=1, inplace=True)
print(df)


df['date of arrival'] = df['arrival_year'].astype(str) + '/' + df['arrival_month'].astype(str)+ '/' +df['arrival_date'].astype(str)
print(df)

#type casting the date column
df['date of arrival'] = pd.to_datetime(df['date of arrival'],format='mixed',errors="coerce")
print(df)

#dropping the columns
df.drop(columns=['arrival_date', 'arrival_month', 'arrival_year'], inplace=True)
print(df)

#checking the isnull values
a=df.isnull().sum()
print(a)

b=df.dropna(inplace=True)
print(b)

c=df.reset_index()
print(c)

d=df.dtypes
print(d)

e=df.nunique()
print(e)

f=df.describe()
print(f)

g=df.replace({'avg_price_per_room': {0: df['avg_price_per_room'].mean()}}, inplace=True)
print(g)

h=df.drop(df[df['no_of_adults'] == 0].index, inplace=True)
print(h)

print(df.head())

# fig, ax = plt.subplots(1,2,figsize=(15,5))
# sns.countplot( x = 'no_of_adults', data = df, ax=ax[0]).set_title('Number of Adult')
# sns.countplot( x = 'no_of_children', data = df, ax=ax[1]).set_title('Number of Childerns')
# plt.show()
#
#
# fig, ax = plt.subplots(1, 2, figsize=(15, 5))
# sns.countplot(x='no_of_weekend_nights', data=df, ax=ax[0]).set_title('Number of weekend nights')
# sns.countplot(x='no_of_week_nights', data=df, ax=ax[1]).set_title('Number of week nights')
# plt.show()



# fig, ax = plt.subplots(2,2,figsize=(20,10))
# # #year of arrival
# ax[0,0].pie(df['date of arrival'].dt.year.value_counts(), labels = [2018,2017]),ax[0,0].set_title('Year of arrival')
# # #month of arrival
# sns.histplot(x = df['date of arrival'].dt.month, ax=ax[0,1], bins=12, hue = df['date of arrival'].dt.year).set_title("Month of arrival")
# # #day of arrival
# sns.histplot(x = df['date of arrival'].dt.day, ax=ax[1,0], bins=31, hue = df['date of arrival'].dt.year).set_title("Day of arrival")
# ###day of week of arrival
# sns.histplot(x=df['date of arrival'].dt.dayofweek, ax=ax[1, 1], bins=7, hue=df['date of arrival'].dt.year).set_title("Day of arrival")
# plt.show()

# fig, ax = plt.subplots(2, 2, figsize=(20, 10))
# fig.subplots_adjust(hspace=0.5)
# sns.countplot(x='type_of_meal_plan', data=df, ax=ax[0, 0]).set_title('Meal Plan')
# ax[0, 0].xaxis.set_tick_params(rotation=90)
# sns.countplot(x='room_type_reserved', data=df, ax=ax[0, 1]).set_title('Room Type')
# ax[0, 1].xaxis.set_tick_params(rotation=90)
# sns.countplot(x='required_car_parking_space', data=df, ax=ax[1, 0]).set_title('car parking space')
# sns.countplot(x='no_of_special_requests', data=df, ax=ax[1, 1]).set_title('Number of special request')
# plt.show()

# sns.histplot(x='lead_time', data=df, bins=100).set_title('Lead Time in days')
# plt.show()

# Market Segment
# sns.countplot(x='market_segment_type', data=df).set_title('Market Segment Type')
# plt.show()


# Guest's previous experience with the hotel
# fig, ax = plt.subplots(1, 3, figsize=(20, 6))
# sns.countplot(x='repeated_guest', data=df, ax=ax[0]).set_title('Repeated Guest')
# sns.histplot(x='no_of_previous_cancellations', data=df, ax=ax[1], bins=9)
# sns.histplot(x='no_of_previous_bookings_not_canceled', data=df, ax=ax[2], bins=9)
# plt.show()

#Average price per room
# sns.histplot(x='avg_price_per_room', data=df, bins=100).set_title('Average price per room')
# plt.show()

#Guest Information and Cancellation
# fig, ax = plt.subplots(1, 2, figsize=(15, 5))
# sns.countplot(x='no_of_adults', data=df, ax=ax[0], hue='booking_status').set_title('No of Adults')
# sns.countplot(x='no_of_children', data=df, ax=ax[1], hue='booking_status').set_title('No of children')
# plt.show()


#Time Spent at Hotel and Cancellation
# fig, ax = plt.subplots(1, 2, figsize=(15, 5))
# sns.countplot(x='no_of_weekend_nights', data=df, ax=ax[0], hue='booking_status').set_title('No of weekend nights')
# sns.countplot(x='no_of_week_nights', data=df, ax=ax[1], hue='booking_status').set_title('No of week nights')
# plt.show()


#Date of Arrival and Cancellation
# fig,ax = plt.subplots(4,2,figsize=(20,20))
# df_2017 = df[df['date of arrival'].dt.year == 2017]
# df_2018 = df[df['date of arrival'].dt.year == 2018]
#
# #year wise
# sns.countplot(x='booking_status', data=df_2017, ax=ax[0,0])
# ax[0,0].set_title('Cancellation in 2017')
# sns.countplot(x='booking_status', data=df_2018, ax=ax[0,1])
# ax[0,1].set_title('Cancellation in 2018')
#
# #month wise
# sns.histplot(x=df_2017['date of arrival'].dt.month, data=df_2017, ax=ax[1,0])
# ax[1,0].set_title('Cancellation by month in 2017')
# sns.histplot(x=df_2018['date of arrival'].dt.month, data=df_2018, ax=ax[1,1])
# ax[1,1].set_title('Cancellation by month in 2018')
#
# #date wise
# sns.histplot(x=df_2017['date of arrival'].dt.day, data=df_2017, ax=ax[2,0])
# ax[2,0].set_title('Cancellation by date in 2017')
# sns.histplot(x=df_2018['date of arrival'].dt.day, data=df_2018, ax=ax[2,1])
# ax[2,1].set_title('Cancellation by date in 2018')
#
# #day of week wise
# sns.histplot(x=df_2017['date of arrival'].dt.dayofweek, data=df_2017, ax=ax[3,0])
# ax[3,0].set_title('Cancellation by day of week in 2017')
# sns.histplot(x=df_2018['date of arrival'].dt.dayofweek, data=df_2018, ax=ax[3,1])
# ax[3,1].set_title('Cancellation by day of week in 2018')
# plt.plot()
# plt.show()
#

#Services and Cancellation
# fig, ax = plt.subplots(2, 2, figsize=(20, 10))
# fig.subplots_adjust(hspace=0.5)
# sns.countplot(x='type_of_meal_plan', data=df, ax=ax[0, 0], hue='booking_status')
# ax[0, 0].xaxis.set_tick_params(rotation=90)
# sns.countplot(x='room_type_reserved', data=df, ax=ax[0, 1], hue='booking_status')
# ax[0, 1].xaxis.set_tick_params(rotation=90)
# sns.countplot(x='required_car_parking_space', data=df, ax=ax[1, 0], hue='booking_status')
# sns.countplot(x='no_of_special_requests', data=df, ax=ax[1, 1], hue='booking_status')
# plt.plot()
# plt.show()

#Lead time and Cancellation
# sns.histplot(x='lead_time', data=df, bins=100, hue='booking_status').set_title('market segment type')
# plt.show()

#Market Segment and Cancellation
# sns.countplot(x = 'market_segment_type', data = df, hue = 'booking_status').set_title('market segment type')
# plt.show()

# Guest's previous experience and Cancellation
# sns.countplot(x='repeated_guest', data=df, hue='booking_status').set_title('repeated guest')
# plt.show()

# Average room price and Cancellation
sns.histplot(x = 'avg_price_per_room', data = df, bins = 100, hue = 'booking_status').set_title('avg price per room')
plt.show()