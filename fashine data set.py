import numpy as np
import cv2
#import nltk
import numpy as np
from numpy import random
import pandas as pd
import statistics
from statistics import mode
import warnings
warnings.filterwarnings('ignore')
#df=pd.read_csv('fashine/myntradataset/styles.csv',error_bad_lines=False,engine='python')
df = pd.read_csv(r"C:\Users\Ashok\Desktop\data analysis\fashinedata\styles.csv", on_bad_lines='skip')
print(df)


df.fillna(0,inplace=True)
M=np.matrix(df)
A=M[:,0]
A=np.ravel(A)
#df=pd.value_counts(np.array(A))
#print(df.head(60))
X=np.zeros((1000,100))
y=np.zeros(1000)
for i in range(1000):
    B=(r'C:\Users\Ashok\Desktop\data analysis\fashinedata\images/')
    C=('.jpg')
    D=str(A[i])
    E=B+D+C
    I1=cv2.imread(E)
    b=cv2.cvtColor(I1,cv2.COLOR_BGR2GRAY)
    I2=cv2.resize(b,(100,100),1)
    Ik=cv2.Canny(I2,80,255)
    I3=np.sum(Ik,axis=0)
    X[i,:]=I3
    y[i]=i
from sklearn import svm
mdl=svm.SVC(kernel='rbf',degree=3)
mdl.fit(X,y)
print('accuracy svm',mdl.score(X,y))
L1=cv2.imread(r'C:\Users\Ashok\Desktop\data analysis\fashinedata\images\42417.jpg')
cv2.imshow('g',L1)
B1=cv2.cvtColor(L1,cv2.COLOR_BGR2GRAY)
L2=cv2.resize(B1,(100,100),1)
Lk=cv2.Canny(L2,80,180)
L3=np.sum(Lk,axis=0)
B=np.matrix(L3)
result = mdl.predict(np.asarray(B))  # Convert to array with np.asarray()
result = mdl.predict(B.A)  # .A is the array attribute of a matrix
#result=mdl.predict(B)
print('result svm',result)
k=np.floor(result)
print('as',k)
f=int(k)
NN=M[f,1]
DD=M[f,2]
AA=M[f,3]
BB=M[f,4]
CC=M[f,5]
print('nn',NN)
print('gg',DD)
print('ee',AA)
print('rr',BB)
print('tt',CC)
'''
if DD=='Apparel':
    GG='Apparel'
if DD=='Accessories':
    GG='Accessories'
if DD=='Footwear':
    GG='Footwear'
if DD=='Personal Care':
    GG='Personal Care'
if DD=='Free Items':
    GG='Free Items'
if DD=='Sporting Goods':
    GG='Sporting Goods'
'''

    
if AA=='Topwear':
    EE='Bottomwear'
if AA=='Bottomwear':
    EE='Topwear'
if AA=='Shoes':
    EE='Shoes'
if AA=='Bags':
    EE='Bags'
if AA=='Watches':
    EE='Watches'
if AA=='Innerwear ':
    EE='Innerwear '
if AA=='Jewellery':
    EE='Jewellery'
if AA=='Eyewear':
    EE='Eyewear'
if AA=='Fragrance':
    EE='Fragrance'
if AA=='Sandal':
    EE='Sandal'
if AA=='Wallets':
    EE='Wallets'
if AA=='Flip Flops':
    EE='Flip Flops'
if AA=='Belts':
    EE='Belts'
if AA=='Socks':
    EE='Socks'
if AA=='Lips':
    EE='Lips'
if AA=='Dress':
    EE='Dress'
if AA=='Loungewear and Nightwear':
    EE='Loungewear and Nightwear'
if AA=='Saree':
    EE='Saree'
if AA=='Nails':
    EE='Nails'
if AA=='Makeup':
    EE='Makeup'
if AA=='Headwear':
    EE='Headwear'
if AA=='Ties':
    EE='Ties'
if AA=='Accessories':
    EE='Accessories'
if AA=='Scarves':
    EE='Scarves'
if AA=='Cufflinks':
    EE='Cufflinks'
if AA=='Apparel Set':
    EE='Apparel Set'
if AA=='Free Gifts':
    EE='Free Gifts'
if AA=='Stoles':
    EE='Stoles'
if AA=='Skin Care':
    EE='Skin Care'
if AA=='Skin':
    EE='Skin'
if AA=='Eyes':
    EE='Eyes'
if AA=='Mufflers':
    EE='Mufflers'
if AA=='Shoe Accessories':
    EE='Shoe Accessories'
if AA=='Sports Equipment':
    EE='Sports Equipment'
if AA=='Gloves':
    EE='Gloves'
if AA=='Hair':
    EE='Hair'
if AA=='Bath and Body':
    EE='Bath and Body'
if AA=='Water Bottle':
    EE='Water Bottle'
if AA=='Umbrellas':
    EE='Umbrellas'
if AA=='Perfumes':
    EE='Perfumes'
if AA=='Beauty Accessories':
    EE='Beauty Accessories'
if AA=='Wristbands':
    EE='Wristbands'
if AA=='Sports Accessories':
    EE='Sports Accessories'
if AA=='Home Furnishing':
    EE='Home Furnishing'
if AA=='Vouchers':
    EE='Vouchers'

if BB=='Jeans':
    RR='Tshirts'
if BB=='Tshirts':
    RR='Jeans'
if BB=='Shirts':
    RR='Jeans'
if BB=='Casual Shoes':
    RR='Casual Shoes'
if BB=='Watches':
    RR='Watches'
if BB=='Sports Shoes':
    RR='Sports Shoes'
if BB=='Kurtas':
    RR='Kurtas'
if BB=='Tops':
    RR='Leggings'
if BB=='Leggings':
    RR='Tops'
if BB=='Handbags':
    RR='Handbags'
if BB=='Heels':
    RR='Heels'
if BB=='Sunglasses':
    RR='Sunglasses'
if BB=='Wallets':
    RR='Wallets'
if BB=='Flip Flops':
    RR='Flip Flops'
if BB=='Sandals':
    RR='Sandals'
if BB=='Briefs':
    RR='Briefs'
if BB=='Belts':
    RR='Belts'
if BB=='Backpacks':
    RR='Backpacks'
if BB=='Socks':
    RR='Socks'
if BB=='Formal Shoes':
    RR='Formal Shoes'
if BB=='Perfume and Body Mist':
    RR='Perfume and Body Mist'
if BB=='Shorts':
    RR='Shorts'
if BB=='Trousers':
    RR='Tshirts'
if BB=='Tshirts':
    RR='Trousers'
if BB=='Flats':
    RR='Flats'
if BB=='Bra':
    RR='Bra'
if BB=='Sarees':
    RR='Sarees'
if BB=='Dresses':
    RR='Dresses'
if BB=='Earrings':
    RR='Earrings'
if BB=='Deodorant':
    RR='Deodorant'
if BB=='Nail Polish':
    RR='Nail Polish'
if BB=='Lipstick':
    RR='Lipstick'
if BB=='Track Pants':
    RR='Tshirts'
if BB=='Tshirts':
    RR='Track Pants'
if BB=='Clutches':
    RR='Clutches'
if BB=='Sweatshirts':
    RR='Sweatshirts'
if BB=='Caps':
    RR='Caps'
if BB=='Sweaters':
    RR='Sweaters'
if BB=='Ties':
    RR='Ties'
if BB=='Jackets':
    RR='Jackets'
if BB=='Innerwear Vests':
    RR='Innerwear Vests'
if BB=='Kurtis':
    RR='Kurtis'
if BB=='Tunics':
    RR='Tunics'
if BB=='Nightdress':
    RR='Nightdress'
if BB=='Pendant':
    RR='Pendant'
if BB=='Capris':
    RR='Capris'

if BB=='Jeans':
    RR='Shirts'
if BB=='Necklace and Chains':
    RR='Necklace and Chains'
if BB=='Lip Gloss':
    RR='Lip Gloss'
if BB=='Night suits':
    RR='Night suits'
if BB=='Trunk':
    RR='Trunk'
if BB=='Skirts':
    RR='Skirts'
if BB=='Scarves':
    RR='Scarves'
if BB=='Ring':
    RR='Ring'
if BB=='Dupatta':
    RR='Dupatta'
if BB=='Cufflinks':
    RR='Cufflinks'
if BB=='Kajal and Eyeliner':
    RR='Kajal and Eyeliner'
if BB=='Accessory Gift Set':
    RR='Accessory Gift Set'
if BB=='Kurta Sets':
    RR='Kurta Sets'
if BB=='Free Gifts':
    RR='Free Gifts'
if BB=='Stoles':
    RR='Stoles'
if BB=='Duffel Bag':
    RR='Duffel Bag'
if BB=='Bangle':
    RR='Bangle'
if BB=='Churidar':
    RR='Churidar'
if BB=='Tracksuits':
    RR='Tracksuits'
if BB=='Face Wash and Cleanser':
    RR='Face Wash and Cleanser'
if BB=='Sunscreen':
    RR='Sunscreen'
if BB=='Shoe Accessories':
    RR='Shoe Accessories'
if BB=='Gloves':
    RR='Gloves'
if BB=='Bath Robe':
    RR='Bath Robe'
if BB=='Hair Colour':
    RR='Hair Colour'
if BB=='Rain Jacket':
    RR='Rain Jacket'
if BB=='Waist Pouch':
    RR='Waist Pouch'
if BB=='Swimwear':
    RR='Swimwear'
if BB=='Lip Care':
    RR='Lip Care'
if BB=='Travel Accessory':
    RR='Travel Accessory'
if BB=='Baby Dolls':
    RR='Baby Dolls'
if BB=='Jumpsuit':
    RR='Jumpsuit'
if BB=='Waistcoat':
    RR='Waistcoat'
if BB=='Basketballs':
    RR='Basketballs'
if BB=='Mascara':
    RR='Mascara'
if BB=='Rompers':
    RR='Rompers'
if BB=='Mask and Peel':
    RR='Mask and Peel'
if BB=='Booties':
    RR='Booties'
if BB=='Rucksacks':
    RR='Rucksacks'
if BB=='Concealer':
    RR='Concealer'
if BB=='Water Bottle':
    RR='Water Bottle'
if BB=='Tights':
    RR='Tights'
if BB=='Shapewear':
    RR='Shapewear'
if BB=='Footballs':
    RR='Footballs'
if BB=='Clothing Set':
    RR='Clothing Set'
if BB=='Blazers':
    RR='Blazers'
if BB=='Salwar and Dupatta':
    RR='Salwar and Dupatta'
if BB=='Wristbands':
    RR='Wristbands'
if BB=='Headband':
    RR='Headband'
if BB=='Body Lotion':
    RR='Body Lotion'
if BB=='Eye Cream':
    RR='Eye Cream'
if BB=='Umbrellas':
    RR='Umbrellas'
if BB=='Shrug':
    RR='Shrug'
if BB=='Nail Essentials':
    RR='Nail Essentials'
if BB=='Toner':
    RR='Toner'
if BB=='Nehru Jackets':
    RR='Nehru Jackets'
if BB=='Face Scrub and Exfoliator':
    RR='Face Scrub and Exfoliator'
if BB=='Robe':
    RR='Robe'
if BB=='Makeup Remover':
    RR='Makeup Remover'
if BB=='Beauty Accessory':
    RR='Beauty Accessory'
if BB=='Lip Plumper':
    RR='Lip Plumper'
if BB=='Lehenga Choli':
    RR='Lehenga Choli'
if BB=='Hat':
    RR='Hat'
if BB=='Trolley Bag':
    RR='Trolley Bag'
if BB=='Tablet Sleeve':
    RR='Tablet Sleeve'
if BB=='Lounge Tshirts':
    RR='Lounge Tshirts'
if BB=='Face Serum and Gel':
    RR='Face Serum and Gel'
if BB=='Ties and Cufflinks':
    RR='Ties and Cufflinks'
if BB=='Rain Trousers':
    RR='Rain Trousers'
if BB=='Key chain':
    RR='Key chain'
if BB=='Hair Accessory':
    RR='Hair Accessory'
if BB=='Ipad':
    RR='Ipad'
if BB=='Mens Grooming Kit':
    RR='Mens Grooming Kit'
if BB=='Cushion Covers':
    RR='Cushion Covers'
if BB=='Body Wash and Scrub':
    RR='Body Wash and Scrub'
if BB=='Suits':
    RR='Suits'
if BB=='Shoe Laces':
    RR='Shoe Laces'
    
if CC=='Black':
    TT='White'
if CC=='White':
    TT='Black'
if CC=='Teal':
    TT='Black'
if CC=='Magenta':
    TT='White'
if CC=='Khaki':
    TT='Skin'
if CC=='Grey Melange':
    TT='Green'
if CC=='Lavender':
    TT='Peach'
if CC=='Skin':
    TT='Blue'
if CC=='Off White':
    TT='Black'
if CC=='Peach':
    TT='Steel'
if CC=='Charcoal':
    TT='Cream'
if CC=='Steel':
    TT='Green'
if CC=='Cream':
    TT='Rose'
if CC=='Mushroom Brown':
    TT='Nude'
if CC=='Sea Green':
    TT='Metallic'
if CC=='Nude':
    TT='Rust'
if CC=='Rose':
    TT='Coffee Brown'
if CC=='Mauve':
    TT='Copper'
if CC=='Coffee Brown':
    TT='Bronze'
if CC=='Metallic':
    TT='Tan'
if CC=='Burgundy':
    TT='Rose'
if CC=='Rust':
    TT='Bronze'
if CC=='Turquoise Blue':
    TT='Tan'
if CC=='Copper':
    TT='Orange'
if CC=='Bronze':
    TT='Orange'
if CC=='Mustard':
    TT=('Yellow')
if CC=='Tan':
    TT='Silver'
if CC=='0':
    TT='White'
if CC=='Taupe':
    TT='Blue'
if CC=='Lime Green':
    TT='Purple'
if CC=='Fluorescent Green':
    TT='Bronze'
if CC=='Multi':
    TT='Taupe'
if CC=='Olive':
    TT='Orange'
if CC=='Orange':
    TT='Lime Green'
if CC=='Maroon':
    TT='Gold'
if CC=='Gold':
    TT='Maroon'
if CC=='Beige':
    TT='Olive'
if CC=='Yellow':
    TT='White'
if CC=='Silver':
    TT='Blue'
if CC=='Purple':
    TT='Silver'
if CC=='Navy Blue':
    TT='Yellow'
if CC=='Pink':
    TT='Purple'
if CC=='Green':
    TT='Black'
if CC=='Red':
    TT='Green'
if CC=='Grey':
    TT='Red'
if CC=='Brown':
    TT='Black'
if CC=='Blue':
    TT='Green'
            

BB=NN
YY=DD
II=EE
OO=RR
WW=TT
UU=BB,YY,II,WW,RR
print(UU)
UU=np.ravel(UU)
print(UU)
print('gg',YY)
print('nn',BB)
print('ee',II)
print('rr',OO)
print('tt',WW)
z=M[0:200,1]
z=np.ravel(z)
for n in range(len(z)):
    if z[n]==BB:
        p=str(z[n])
        PP=M[n,0]
        #print('1',PP,p)

s=M[0:200,2]
s=np.ravel(s)
for v in range(len(s)):
    if s[v]==YY:
        AS=str(s[v])
        AZ=M[v,0]
        #print('2',AS,AZ)

k=M[0:200,3]
k=np.ravel(k)
for m in range(len(k)):
    if k[m]==II:
        er=str(k[m])
        ep=M[m,0]
        #print('3',er,ep)

u=M[0:2000,4]
u=np.ravel(u)
for h in range(len(u)):
     if u[h]==OO:
         we=str(u[h])
         wr=M[h,0]
         #print('4',we,wr)

I=M[0:2000,5]
I=np.ravel(I)
for l in range(len(I)):
    if I[l]==WW:
        pt=str(I[l])
        Pg=M[l,0]
        #print('5',Pt,Pg)

        
AAS=(PP,AZ,ep,wr,pg)
print(AAS)
QQW=statistics.mode([AAS])
print('final',QQW)
for i in range(len(QQW)):
    B=str(QQW[i])
    #print(B)
    A=(r'C:\Users\Ashok\Desktop\data analysis\fashinedata\images/')
    C=('.jpg')
    D=A+B+C
    print(D)
    L1=cv2.imread(D)
    cv2.imshow('g',L1)
'''

BB=NN
YY=DD
II=EE
OO=RR
WW=TT
UU=BB,YY,II,WW,RR
print(UU)
UU=np.ravel(UU)
#print(UU)
z=M[0:200,1]
z=np.ravel(z)
for n in range(len(z)):
    if z[n]==BB:
        p=str(z[n])
        PP=M[n,0]
        #print('1',PP,p)

s=M[0:200,2]
s=np.ravel(s)
for v in range(len(s)):
    if s[v]==YY:
        AS=str(s[v])
        AZ=M[v,0]
        #print('2',AS,AZ)

k=M[0:200,3]
k=np.ravel(k)
for m in range(len(k)):
    if k[m]==II:
        er=str(k[m])
        ep=M[m,0]
        #print('3',er,ep)

u=M[0:2000,4]
u=np.ravel(u)
for h in range(len(u)):
     if u[h]==OO:
         we=str(u[h])
         wr=M[h,0]
         #print('4',we,wr)

I=M[0:2000,5]
I=np.ravel(I)
for xx in range(len(I)):
    if I[xx]==WW:
         pt=str(I[xx])
         pp=M[xx,0]
         #print(pp)
         #print('5',Pt,Pg)

        
AAS=(PP,AZ,ep,wr,pp)
print(AAS)
QQW=statistics.mode([AAS])
print('final',QQW)
for i in range(len(QQW)):
    B=str(QQW[i])
    #print(B)
    A=(r'C:\Users\Ashok\Desktop\data analysis\fashinedata\images/')
    C=('.jpg')
    D=A+B+C
    print(D)
    L1=cv2.imread(D)
    cv2.imshow('g',L1)





#generator
def returnsomething():
     yield 5
     yield "ashok"
     yield 6
     yield 7
     yield True
     yield "omkar"
     yield -5

o = returnsomething()

for i in o:
    print(i)

#decorator
def mydecorator(fun):
        print("Helloo")
        def wrapper():
            fun()
        print("Hii")
        return wrapper

@mydecorator
def something():
    print("something")

something()

'''


