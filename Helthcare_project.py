import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import requests
from bs4 import BeautifulSoup
import mysql.connector



dff=pd.read_excel('hospital_beds_data.xlsx')
print(dff)