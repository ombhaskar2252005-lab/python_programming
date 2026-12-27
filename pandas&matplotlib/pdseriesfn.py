import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# function of pandas series
df = pd.read_csv('pandas&matplotlib/subs.csv')
subs = df["Subscribers gained"] #converted dataframe into series
print(type(subs))
df1 = pd.read_csv('pandas&matplotlib/kohli_ipl.csv')
run = df1["runs"]
print(type(run))
# print(run.astype('int16'))
print(run[run.between(51,99)])
# print(subs.clip(100,200))

temp = pd.Series([1,1,1,2,3,2,2,3,4,4,5])
print(temp.drop_duplicates())
print(temp.duplicated().sum()) #tell about how many duplicate number is there
print(run.duplicated().sum())

temp1 = pd.Series([1,np.nan,7,np.nan,5,8,9,np.nan])
print(temp1)
print(temp1.isnull().sum()) # tell about total null
print(temp1.dropna())
print(temp1.fillna(0))
print(run[run.isin([49,99])])
print()