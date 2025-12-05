import numpy as np
import pandas as pd
import glob
from itertools import zip_longest
model_collateral_raw=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\data\model_collateral.csv')
#print(model_collateral_raw)
model_config_raw=pd.read_csv(r'C:\Users\Ashok\Desktop\data analysis\data\model_config.csv')
#print(model_config_raw)
path="C:\\users\\Ashok\\Desktop\\data analysis\\data\\model_auth_Rep\\"
all_file=glob.glob(path+"*.csv")
model_auth_Rep_raw=[]
for i in all_file:
    data=pd.read_csv(i)
    model_auth_Rep_raw.append(data)
    #print(model_auth_Rep_raw)
#data =list(zip_longest(*model_auth_Rep_raw,fillvalue=None))
#df = pd.DataFrame(data).transpose()
#print(df)
#print(np.shape(df))
