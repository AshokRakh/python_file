import numpy as np
import cv2
#import nltk
import numpy as np
from numpy import random
import pandas as pd
import statistics
from statistics import mode
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')
df=pd.read_csv(r"C:\Users\Ashok\Desktop\data analysis\fashinedata\myntradataset\styles.csv",on_bad_lines='skip')
#print(df)
df.fillna(0,inplace=True)
M=np.matrix(df)
A=M[:,0]
print(A)
A=np.ravel(A)
print(A)
X=np.zeros((1000,100))
y=np.zeros(1000)
for i in range(1000):
    B=(r'C:\Users\Ashok\Desktop\data analysis\fashinedata\myntradataset\images/')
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
L1=cv2.imread(r'C:\Users\Ashok\Desktop\data analysis\fashinedata\myntradataset\images\15970.jpg')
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
#print(M[f,9])
NN=M[f,1]
DD=M[f,2]
AA=M[f,3]
BB=M[f,4]
CC=M[f,5]
print('gender',NN)
print('masterCategory',DD)
print('subCategory',AA)
print('articleType',BB)
print('baseColiur',CC)
