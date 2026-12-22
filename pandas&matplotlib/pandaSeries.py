import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#list
country = ['Brazil','Russia','India','China']
s=pd.Series(country)
print(s)
run = [13,78,65,90]
r=pd.Series(run)
print(r) #so the s and r will have there own index starting from 0 to 3
print("Sum: ",r.sum())

print()

# custom index
marks = [65,78,90,80]
subjects = ['Maths','Chemistry','English','Python']
#m = pd.Series(marks,index=subjects)
m = pd.Series(marks,index=subjects,name='Student marks')
print(m) # here we have given our own index to the series
print(m*2)

print()
#dictionary
marks_dict = {
    'Maths':65,
    'Chemistry':78,
    'English':90,
    'Python':80
    }
m1 = pd.Series(marks_dict,name='Student marks')
print(m1) # here we have created series from dictionary so the keys will be the index

#series attrinbutes
print(m1.name)
print(m1.size)
print(m1.index)

print()
# Series using read_csv file
df = pd.read_csv('pandas&matplotlib/subs.csv')
r1 = df["Subscribers gained"] #converted dataframe into series
print(r1) # here we have created series from csv file 
run = pd.read_csv('pandas&matplotlib/kohli_ipl.csv',index_col='match_no') # it is in dataframe
print(run)
print(r1.head())# print first 5 rows of the series
print(run.head(3)) #here we given top 3 rows to print
print(run.tail(10)) # print last 10 rows of the series
print(r1.sample(5)) # print random 5 rows of the series
print(run.value_counts()) # print the count of each unique value in the series
print(run.sort_values(by='runs',ascending=False)) # sort the series by runs in descending order
print(run.sort_values(by='runs',ascending=True)) # sort the series by runs in ascending order
print(run.count()) # print the count of non-null values in the series
print(r1.sum()) # print the sum of all values in the series
print()
print(r1.mean()) # print the mean of all values in the series
print(run.median())
print(r1.mode())
# std and variance are there too

print(r1.max()) #min also there
print(run.describe()) # print the summary of the series

# Series Indexing
# so series does not work on negative indexing like list and tuple but it works on positive indexing and also on custom indexing
x = pd.Series([12,13,45,67,87]) 
print(x[1]) # here we have given index 1 so it will print the value at index 1
print(r1[0:3]) # here we have given index 0 to 3 so it will print the values from index 0 to 2
print(run[1:5:2]) # here we have given index 1 to 5 with step 2 so it will print the values from index 1 to 4 with step 2
print(run[1:2])

# editing series
m1.iloc[1] = 100
print(m1)
m1['Maths'] = 90
print(m1)
run.iloc[2:4,0] = [100,100]
print(run)
# series with python function
print(len(r1))
#print(dir(r1))
print(r1.min())
print(run.max())
print(r1.std())
print()
print(r1.sort_values())
# for i in r1:
#     print(i)
#airthmetic op
print(100-m1)
print(run >=50)
#boolean index
#ye sirf series pe work karega run df ha
print(r1[r1>=50]).__sizeof__
print(r1[r1 == 33])
#graph
r1.plot()
plt.show()
print(r1.value_counts().head(10).plot(kind='bar'))
plt.show()