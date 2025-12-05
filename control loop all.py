 #for loop
'''
a=[1,2,3,4,5,6,7,8]
for i in a:
    print(i*2)
aa=['ashok','ganesh','ruturaj','pushkaraj']
for i in aa:
    #print(i,'Rakh')
    if i=='ganesh':
        print(i,'Rakh')
    if i=='ruturaj':
        print(i,'tapse')
    if i=='pushkaraj':
        print(i,'dharamdikari')
# while loop
a=int(input('enter your valuve'))
while a<10:# a less than 10 
    print(a,'thank you')
    a=a+1

#break statement
aa=['ashok','ganesh','ruturaj','pushkaraj']
for i in aa:
    print(i)
    if i=='ruturaj':
        break
# continue
aa=['ashok','ganesh','ruturaj','pushkaraj']
for i in aa:
    print(i)
    if i=='ganesh':
        continue

# nested loop
x=[1,2]
y=[3,4]
for i in x:
    for j in y:
        print(i,j)

#range statement
for i in range(1,11):
    print(i)
'''