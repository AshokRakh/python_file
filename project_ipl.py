import pandas as pd 
import duckdb
import matplotlib.pyplot as plt
import seaborn as sns



df=pd.read_csv(r"C:\\Users\\Ashok\\Desktop\\data analysis\\matches.csv")
print(df.columns)

a1=duckdb.query("select count(winner) as top,winner from df group by winner order by top desc limit 10").df()


# plt.bar(aa["winner"],aa["top"])
# plt.show()

az=duckdb.query("select count(result) as results,result from df group by result order by results desc").to_df()
# print(az)

aa=duckdb.query("select player_of_match,count(player_of_match) as total_player_of_match from df group by player_of_match order by total_player_of_match desc limit 10 ").to_df()
#print(aa)

# plt.pie(aa["total_player_of_match"],labels=aa["player_of_match"])
#plt.bar(aa["player_of_match"],aa["total_player_of_match"])
# plt.plot(aa["player_of_match"],aa["total_player_of_match"])
# plt.xticks(rotation=40)
# plt.show()

df1=duckdb.query("SELECT winner,COUNT(*) AS wins_after_batting_second FROM df WHERE toss_decision = 'field' AND result = 'normal' AND winner = toss_winner GROUP BY winner ORDER BY wins_after_batting_second DESC").to_df()
# print(df1)


df1=duckdb.query("SELECT winner,COUNT(*) AS wins_after_batting_second FROM df WHERE toss_decision = 'bat' AND result = 'normal' AND winner = toss_winner GROUP BY winner ORDER BY wins_after_batting_second DESC").to_df()
# print(df1)

a2=df['player_of_match'].value_counts()[0:5]
# print(a2,aa)
ipl=df

# plt.figure(figsize=(5,5))
# plt.bar(list(ipl['player_of_match'].value_counts()[0:5].keys()),list(ipl['player_of_match'].value_counts()[0:5]))
# plt.show()

a3=ipl['toss_winner'].value_counts()
# print(a3)

#Extracting the records where a team won batting first
batting_first=ipl[ipl['win_by_runs']!=0]
# print(batting_first)