import pandas as pd 
import duckdb as db
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

Match_Data=pd.read_csv(r"C:\\Users\\Ashok\\Desktop\\data analysis\\matches.csv")
# #print(Match_Data)
# #print(Match_Data.columns)

# a=Match_Data['winner'].value_counts([10])
# #print(a)

# aa=db.query('select winner as top_winner,count(winner) as winners from Match_Data group by winner order by winners desc limit 5').to_df()
# # print(aa)

# # colors=['red','black','orange','yellow','red']
# # plt.bar(aa['top_winner'],aa['winners'],color=colors)

# # plt.xlabel('Winner')
# # plt.ylabel('matches')
# # plt.title('top 5 winner team')
# # plt.xticks(rotation=90)
# # plt.show()


# Find the team that has won the most matches in a single season.

# df=db.query('select  season,winner, count(winner) as total_match from Match_Data group by winner,season order by total_match desc limit 7').to_df()
# # print(df)


# # Create the plot
# sns.barplot(data=df, x='season', y='total_match', hue='winner')

# plt.title('Total Matches Won by Each Team Across Seasons')
# plt.xlabel('Season')
# plt.ylabel('Total Matches')
# plt.show()


# --List all players who have won more than 5 "Player of the Match" awards.
df=db.query('select player_of_match,count(player_of_match) as total_awards from Match_Data group by player_of_match having  count(player_of_match) >=5 order by total_awards desc limit 5').df()
#print(df)	 


# colors=['red','black','orange','yellow','red']
# plt.bar(df['player_of_match'],df['total_awards'],color=colors)

# plt.xlabel('player_of_match')
# plt.ylabel('total_awards')
# plt.title('top 5 player_of_match')
# plt.xticks(rotation=90)
# plt.show()

# --Get the venues where more than 10 matches have been played.
dff=db.query('select venue,count(venue) as total_match from Match_Data group by venue having count(venue) >= 10 order by total_match desc')
#print(dff)

# --Find the city where the highest number of finals (last match of each season) were played.
aa=db.query('SELECT city, COUNT(*) AS count_match FROM (SELECT season, city,ROW_NUMBER() OVER (PARTITION BY season ORDER BY id DESC) AS rn FROM Match_Data) AS ashok WHERE rn = 1 GROUP BY city ORDER BY count_match DESC ')
#print(aa)

ab=db.query('SELECT city, COUNT(*) AS finals_hosted FROM Match_Data WHERE id IN (SELECT MAX(id) FROM Match_Data GROUP BY season) GROUP BY city ORDER BY finals_hosted DESC')
# print(ab)

# --Using a CTE, calculate the total matches played by each team across all seasons.

# aa = db.query('''
#     with total_match as (
#         select team1 from Match_data 
#         union all 
#         select team2 from Match_data
#     ) 
#     select team1, count(*) as matches 
#     from total_match 
#     group by team1 
#     order by matches desc
# ''')

# result_df = aa.df()

# WITH AllMatches AS (
#     SELECT team1 AS team FROM Match_Data
#     UNION ALL
#     SELECT team2 AS team FROM Match_Data
# )
# SELECT 
#     team,
#     COUNT(*) AS total_matches_played
# FROM AllMatches
# GROUP BY team
# ORDER BY total_matches_played DESC;

# --With a recursive CTE, generate all seasons from the minimum to maximum year present in the dataset.

# DECLARE @min_season INT, @max_season INT;

# SELECT @min_season = MIN(season), @max_season = MAX(season)
# FROM Match_Data;

# WITH seasons AS (
#     SELECT @min_season AS season
#     UNION ALL
#     SELECT season + 1
#     FROM seasons
#     WHERE season < @max_season
# )
# SELECT season
# FROM seasons
# ORDER BY season;

# --Create a CTE to get the win percentage of each team (wins ÷ matches played)


# With TeamMatch as (
#            SELECT 
#         team,
#         COUNT(*) AS matches_played,
#         SUM(CASE WHEN winner = team THEN 1 ELSE 0 END) AS wins
#     FROM(       
#          SELECT team1 AS team, winner FROM Match_Data
#         UNION ALL
#         SELECT team2 AS team, winner FROM Match_Data) as all_match
# 		group by team)
# 		select * ,
# 		ROUND(wins * 100.0 / matches_played, 2) AS win_percentage
# 		from TeamMatch;




# select winner,count(winner) from Match_Data group by winner



# --Using a CTE, find the average margin of victory (runs/wickets) per season.

# WITH VictoryMargins AS (
#     SELECT 
#         season,
#         CASE 
#             WHEN win_by_runs > 0 THEN win_by_runs 
#             WHEN win_by_wickets > 0 THEN win_by_wickets 
#             ELSE 0 
#         END AS margin,
#         CASE 
#             WHEN win_by_runs > 0 THEN 'runs' 
#             WHEN win_by_wickets > 0 THEN 'wickets' 
#             ELSE 'tie/superover' 
#         END AS margin_type
#     FROM Match_Data
#     WHERE winner IS NOT NULL AND result = 'normal'
# )

# SELECT 
#     season,
#     AVG(CASE WHEN margin_type = 'runs' THEN margin END) AS avg_runs_margin,
#     AVG(CASE WHEN margin_type = 'wickets' THEN margin END) AS avg_wickets_margin,
#    COUNT(CASE WHEN margin_type = 'runs' THEN 1 END) AS wins_by_runs,
#    COUNT(CASE WHEN margin_type = 'wickets' THEN 1 END) AS wins_by_wickets,
#     COUNT(CASE WHEN margin_type = 'tie/superover' THEN 1 END) AS ties_or_superovers
# FROM VictoryMargins
# GROUP BY season
# ORDER BY season;



# --List all matches played in the 2017 season.

az=db.query('select count(*) from Match_Data where season = 2017').df()
#print(az)

# -- Find the total number of matches played in each season.

df=db.query('select season,count(*) as Total_Match_season from Match_Data group by season order by season desc').df()
# print(df)

# --Find all distinct seasons in the dataset.
# select 
#     season
# 	from Match_Data
# 	group by season;

ddf=db.query('select distinct season from Match_Data;')
print(df)

# --List all unique teams that played across seasons.
# SELECT team1 AS team_name FROM Match_Data
# UNION 
# SELECT team2 AS team_name FROM Match_Data;

# SELECT DISTINCT team
# FROM (
#     SELECT team1 AS team FROM Match_Data
#     UNION
#     SELECT team2 AS team FROM Match_Data
# ) AS all_teams
# ORDER BY team;


# --Show the total number of matches played in each season.
# select 
#       season,
# 	  count(*) as Total_Match_season
# 	  from Match_Data
# 	  group by season
# 	  order by season desc;

# --Find all matches played in Mumbai.

# select 
#    count(*) 
#    from Match_Data 
#    where city ='mumbai';

# select 
#      count(*)  as Total_match_wankhede
# 	 from Match_Data 
# 	 where venue = 'Wankhede Stadium';

# SELECT 
#     COUNT(*) AS total_matches_at_wankhede
#      FROM 
#     Match_Data
#     WHERE 
#     venue LIKE '%Wankhede%';


# --Display the top 5 venues where the most matches were hosted.

# select 
#     top 5 venue,
# 	count(*) as total_match 
# 	from Match_Data
# 	group by venue 
# 	order by total_match desc;


# --Aggregation & GROUP BY

# --Count how many matches each team has won overall.

# select 
#       winner, 
# 	   count(*) as total_match_win
# 	   from Match_Data
# 	   group by winner
# 	   order by total_match_win desc;

# --Find which player won the most “Player of the Match” awards.

# select 
#       player_of_match, 
# 	    count(*) as total_awards
# 		from Match_Data
# 		group by  player_of_match
# 		order by total_awards desc;

# --Show the city with the highest number of matches played.
# select 
#       top 1
#     city,
# 	count(*) as total_match
# 	from Match_Data
# 	group by city
# 	order by total_match desc;

# --Find the team that has won the most matches in a single
# SELECT 
#     season,
#     winner,
#     COUNT(*) AS wins
#      FROM Match_Data
#     WHERE winner IS NOT NULL
#     GROUP BY season, winner
#     ORDER BY wins DESC


# --Find the team that has won the most tosses.

# select 
#      toss_winner,
# 	 count(*) as wins
#       from Match_Data
# 	  group by toss_winner
# 	  order by wins desc

# --Find the player who won “Player of the Match” in the most finals (last match of each season).
# SELECT 
#     player_of_match,
#     COUNT(*) AS finals_awards
# FROM 
#     Match_Data
# WHERE 
#     id IN (
#         SELECT MAX(id) 
#         FROM Match_Data 
#         GROUP BY season
#     )
# GROUP BY 
#     player_of_match
# ORDER BY 
#     finals_awards DESC

# SELECT MAX(id) 
#         FROM Match_Data 
#         GROUP BY season

# --List teams that never won a match in any season.

# SELECT *
# FROM (
#     SELECT team1 AS team FROM Match_Data
#     UNION
#     SELECT team2 AS team FROM Match_Data
# ) AS all_teams
# WHERE team NOT IN (
#     SELECT DISTINCT winner
#     FROM Match_Data)
# ORDER BY team;

# --Find the match where the maximum win_by_runs occurred.
# select 
#       top 1
#      winner,
# 	 max(win_by_runs)as win_by_runs 
# 	 from Match_Data 
# 	 group by winner 
# 	 order by win_by_runs desc;


# SELECT 
#     id,
#     season,
#     date,
#     team1,
#     team2,
#     winner,
#     win_by_runs,
#     venue
# FROM 
#     Match_Data
# WHERE 
#     win_by_runs = (
#         SELECT MAX(win_by_runs) 
#         FROM Match_Data
#     );

# --Find the match where the maximum win_by_wickets occurred.
# select 
#       top 1
#      winner,
# 	 max(win_by_wickets)as win_by_wickets
# 	 from Match_Data 
# 	 group by winner 
# 	 order by win_by_wickets desc;

# SELECT 
#     id,
#     season,
#     date,
#     team1,
#     team2,
#     winner,
#     win_by_wickets,
#     venue
# FROM 
#     Match_Data
# WHERE 
#     win_by_wickets = (
#         SELECT MAX(win_by_wickets) 
#         FROM Match_Data
#     );


# --CTE & Window Functions
# use sales
# --Using a CTE, calculate total matches played by each team across all seasons.
# with total_match as (
#             select team1 as team from Match_Data
# 			union all
# 			select team2 as team from Match_Data)
# 			select *,
# 			count(*) as total_play_match
# 			from total_match
# 			group by team
# 			order by total_play_match desc;


# --With CTE, generate all seasons from the minimum to maximum year in the dataset.

# SELECT MIN(season) AS min_season, MAX(season) AS max_season
#     FROM Match_Data

# with season_bounds AS(
#                 select
# 				* 
# 				from Match_Data)
# 				select season 
# 				from season_bounds
# 				group by season;

# -

# --Using ROW_NUMBER(), list the top 3 venues with the most matches in each season.
# WITH venue_counts AS (
#     SELECT 
#         season,
#         venue,
#         COUNT(*) AS match_count,
#         ROW_NUMBER() OVER (PARTITION BY season  ORDER BY COUNT(*) DESC) AS rn
#     FROM Match_Data
#     GROUP BY season, venue)
#          SELECT
# 		 season, 
# 		 venue, 
# 		 match_count
#            FROM venue_counts
#            WHERE rn <= 3
#          ORDER BY season desc, match_count DESC;


# ---Find the top 3 players with the most “Player of the Match” awards per season.

# WITH player_awards AS (
#     SELECT 
#         season,
#         player_of_match,
#         COUNT(*) AS awards,
#         ROW_NUMBER() OVER (PARTITION BY season ORDER BY COUNT(*) DESC) AS rn
#          FROM Match_Data
#         GROUP BY season, player_of_match)
#           SELECT 
# 		  season, 
# 		  player_of_match, 
# 		  awards
#             FROM player_awards
#             WHERE rn <= 3
#               ORDER BY season desc, awards DESC;


# --Season Champions
# --Find the winner (team with the most wins) for each season.
# with most_wins as(
#                 select 
# 				season,
# 				winner,
# 				 COUNT(*) AS wins
# 				from Match_Data 
# 				GROUP BY season, winner),

# 				rankes as(
# 				select season,
# 				winner,
# 				wins,
# 				ROW_NUMBER()  over (PARTITION BY  season order by wins desc) as rnc
# 				from most_wins)
# 				select * from rankes where rnc =1 
				

# --Most Player of the Match Awards
# --Which player has won the most player_of_match awards across all seasons?
# SELECT TOP 5
#     player_of_match,
#     COUNT(*) AS awards
# FROM Match_Data
# WHERE player_of_match IS NOT NULL
# GROUP BY player_of_match
# ORDER BY awards DESC;


# --Home Advantage
# --For each team, calculate how many matches they won when playing in their home city.
# SELECT 
#     winner AS team,
#     city AS home_city,
#     COUNT(*) AS home_wins
# FROM Match_Data
# WHERE winner IS NOT NULL
#  GROUP BY winner, city
# ORDER BY home_wins DESC;

# SELECT 
#     winner AS team,
#     city AS home_city,
#     COUNT(*) AS home_wins
# FROM Match_Data
# WHERE winner IS NOT NULL
#   AND (
#         (winner = 'Mumbai Indians' AND city = 'Mumbai') OR
#         (winner = 'Chennai Super Kings' AND city = 'Chennai') OR
#         (winner = 'Kolkata Knight Riders' AND city = 'Kolkata') OR
#         (winner = 'Royal Challengers Bangalore' AND city = 'Bangalore') OR
#         (winner = 'Sunrisers Hyderabad' AND city = 'Hyderabad') OR
#         (winner = 'Delhi Capitals' AND city = 'Delhi') OR
#         (winner = 'Delhi Daredevils' AND city = 'Delhi') OR
#         (winner = 'Kings XI Punjab' AND city IN ('Chandigarh', 'Mohali')) OR
#         (winner = 'Rajasthan Royals' AND city = 'Jaipur') OR
#         (winner = 'Deccan Chargers' AND city = 'Hyderabad') OR
#         (winner = 'Gujarat Lions' AND city = 'Rajkot') OR
#         (winner = 'Kochi Tuskers Kerala' AND city = 'Kochi') OR
#         (winner IN ('Rising Pune Supergiant', 'Rising Pune Supergiants') AND city = 'Pune') OR
#         (winner = 'Pune Warriors' AND city = 'Pune')
#       )
# GROUP BY winner, city
# ORDER BY home_wins DESC;

# --Toss vs Match Winner
# --What percentage of matches were won by the team that also won the toss?
# SELECT 
#     CAST(SUM(CASE WHEN winner = toss_winner THEN 1 ELSE 0 END) AS FLOAT) * 100 
#          / COUNT(*) AS toss_win_percentage
# FROM Match_Data
# WHERE winner IS NOT NULL;

# --Venue Dominance
# --with the team with the highest win percentage at each venue.
# WITH team_venue_performance AS (
#   SELECT
#     venue,
#     team,
#     total_matches,
#     wins,
#     ROUND((wins * 100.0 / total_matches), 2) AS win_percentage,
#     RANK() OVER (PARTITION BY venue ORDER BY (wins * 1.0 / total_matches) DESC) AS rank
#   FROM (
#     SELECT
#       venue,
#       team,
#       COUNT(*) AS total_matches,
#       SUM(CASE WHEN winner = team THEN 1 ELSE 0 END) AS wins
#     FROM (
#       SELECT venue, team1 AS team, winner FROM Match_Data
#       UNION ALL
#       SELECT venue, team2 AS team, winner FROM Match_Data
#     ) all_matches
#     GROUP BY venue, team
#     HAVING COUNT(*) >= 5
#   ) venue_stats
# )
# SELECT
#   venue,
#   team,
#   total_matches,
#   wins,
#   win_percentage
# FROM team_venue_performance
# WHERE rank = 1
# ORDER BY win_percentage DESC;
# --Super Over Matches
# --Identify all matches that ended in a tie and went into a Super Over (if recorded).
# select * from Match_Data
# --Win Margin Analysis
# --Which team has the highest win margin by runs?

# --Which team has the highest win margin by wickets?

# --Toss Decision Trends
# --For each season, count how many times teams chose to bat vs field after winning the toss.

# --Head-to-Head Rivalry
# --Between Mumbai Indians and Chennai Super Kings, which team has more wins head-to-head?

# --Most Consistent Team
# --Find the team with the highest overall win percentage across all seasons.

# --Big Match Winners
# --Which team has won the most finals (last match of each season)?

# --Longest Winning Streak (bonus challenge)
# --Find the maximum number of consecutive wins for any team across seasons.
