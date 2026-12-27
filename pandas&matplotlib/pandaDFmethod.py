import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
marks = pd.DataFrame([
    [100,80,10],
    [90,70,7],
    [120,100,14],
    [80,70,14],
    [80,70,14]
],columns=['iq','marks','package'])
print(marks)
# value_counts and it is applicable for both dataframe and series
print(marks.value_counts())
movies = pd.read_csv('pandas&matplotlib/movies.csv')
# print(movies)
ipl = pd.read_csv('pandas&matplotlib/ipl-matches.csv')
# print(ipl)
# find who won playerofmatch in final and semifinal
print(ipl[~ipl['MatchNumber'].str.isdigit()]['Player_of_Match'].value_counts())
print(ipl['TossDecision'].value_counts().plot(kind='pie'))
# plt.show()

#sort_values applicable for both series and dataframe
print(marks.sort_values('iq'))

students = pd.DataFrame(
    {
        'name':['nitish','ankit','rupesh',np.nan,'mrityunjay',np.nan,'rishabh',np.nan,'aditya',np.nan],
        'college':['bit','iit','vit',np.nan,np.nan,'vlsi','ssit',np.nan,np.nan,'git'],
        'branch':['eee','it','cse',np.nan,'me','ce','civ','cse','bio',np.nan],
        'cgpa':[6.66,8.25,6.41,np.nan,5.6,9.0,7.4,10,7.4,np.nan],
        'package':[4,5,6,np.nan,6,7,8,9,np.nan,np.nan]

    }
)
# print(students)
print(students.sort_values('name')) # missing value will be in end

# sorting on multiple columns
print(movies.sort_values(['year_of_release','title_x']))

# rank it is applicable on only series
batsman = pd.read_csv('pandas&matplotlib/batsman_runs_ipl.csv')
# print(batsman)
# rank we give top rank to highest runs one but its default is ascending
batsman['batting_rank'] = batsman['batsman_run'].rank(ascending=False)
print(batsman.sort_values('batting_rank'))
#batting_rank is the new column

#sort_index applicable for series and dataframe
marks1 = {
    'maths':67,
    'english':57,
    'science':89,
    'hindi':100
}

marks_series = pd.Series(marks1)
print(marks_series.sort_index()) #alphabetical order me sort kr dega index ko
# sort_index for dataframe
print(movies.sort_index(ascending=False))

# set_index applicable for dataframe only it make any column index
batsman = batsman.set_index('batter')
print(batsman)

#reset_index applicable for both df and series -> reverse the set index
batsman = batsman.reset_index()
print(batsman)

# rename for dataframe
print(movies.rename(columns={'imdb_id':'imdb','poster_path':'link'}))

#unique for series help to find unique elements
temp = pd.Series([1,3,4,1,5,3,7,8,np.nan])
print(temp.unique())

# nunique (series & dataframe) count the unique values does not count nan
print(temp.nunique())

print()

# isnull (series & dataframe)
# first for series
print(students['name'].isnull()) #give output in true(for nan value) and false(for given value) 
print(students['name'][students['name'].isnull()])
# for dataframe
print(students.isnull()) #apply on all column of student table 

#notnull (series and dataframe) and opposite of isnull 
# for series
print(students['name'].notnull()) # true for given value and false for nan value
#for dataframe
print(students.notnull()) 

# hasnans (series)
print(students['name'].hasnans) # it just give one word true or false, true for missing value and false for not missing value

# dropna (series & dataframe) remove missing value
# 1. for series
print(students['name'].dropna())
# 2. for dataframe
print(students.dropna()) # this remove a row which one nan value
print(students.dropna(how='all'))
print()
# remove the row which have nan in name
print(students.dropna(subset=['name']))

print()
# fillna (series & dataframe) it add value in place of nan
# for series
print(students['name'].fillna('unknown'))
# for dataframe
print(students.fillna('lol'))
# ffill the nan value with given value above
print(students['name'].ffill())
print(students.ffill()) 
# bfill 
print(students['name'].bfill())

# drop duplicate (series and dataframe)
# series
print(temp.drop_duplicates())
# dataframe
print(marks.drop_duplicates())

# drop for both
#series
print(temp.drop(index = [0,8]))
# dataframe
print(students.drop(columns=['branch','cgpa']))
print(students.drop(index=[0,8])) # for row

#isin (for both)
data = [10, 20, 30, 40, 50]
s = pd.Series(data)
print(s.isin([20,40]))

#dataframe
df = pd.DataFrame({
    'Name': ['Aman', 'Rahul', 'Rohit'],
    'Marks': [80, 90, 70]
})

print(df.isin([80, 'Aman']))