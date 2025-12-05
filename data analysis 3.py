import pandas as pd
comments=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\dataset\comments.csv')
Posts=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\dataset\posts.csv')
posttypes=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\dataset\posttypes.csv')
Users=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\dataset\users.csv')
#print(comments)
#print(posts)
#print(posttypes)
#print(users)

#Find the display name and no. of posts created by the user who has got maximum reputation.
import duckdb
# d1=duckdb.query("select a.displayname,b.id,a.reputation from Users a,Posts b where a.id=b.id order by a.reputation desc limit 3").df()
# print(d1)

d1=duckdb.query("select displayname,reputation from Users order by reputation desc limit 3").df()
print(d1)

#Find the average age of users on the Stack Overflow site.
aa=duckdb.query("select avg(age) from Users").df()
#print(aa)

#3.Find the display name of user who posted the oldest post on Stack Overflow (in terms of date).
ab=duckdb.query("select a.displayname, b.creationdate from Users a,Posts b where a.id=b.id order by b.creationdate asc limit 1")
#print(ab)

#4.Find the display name and no. of comments done by the user who has got maximum reputation.
ac=duckdb.query("select a.displayname,b.id,a.reputation from Users a,comments b where a.id=b.id order by a.reputation desc limit 1")
#print(ac)

#5.Find the display name of user who has created maximum no. of posts on Stack Overflow. Overflow.
#az=duckdb.query("Select a.displayname,count(b.id) as t from Users a,Posts b where a.id=b.id order by t desc limit 1")
az=duckdb.query("Select ANY_VALUE(a.displayname), count(b.id) as t from Users a, Posts b where a.id=b.id order by t desc limit 1")
#print(az)

#6.Find the owner name and id of user whose post has got maximum no. of view counts so far.

aa1=duckdb.query("Select a.owneruserid, a.viewcount,b.id from Posts a,Users b where a.id=b.id order by a.viewcount desc limit 1")
#print(aa1)

#7.find the title and owner name of post who has got maximum no. of Comment count.
as1=duckdb.query("Select title,owneruserid, commentcount from Posts order by commentcount desc limit 1")
#print(as1)

#8.Find the location which has maximum no of Stack Overflow users.

az1=duckdb.query("Select loc,count(id) as t  from Users group by loc order by t desc limit 1;")
#print(az1)

#9.Find the total no. of answers, posts, comments created by Indian users.

ax1=duckdb.query("Select a.id, a.answercount, a.commentcount,b.loc from Posts a,Users b where a.id=b.id and loc like '%india%'")
#print(ax1)
