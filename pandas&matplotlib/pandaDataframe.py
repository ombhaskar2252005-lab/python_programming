import numpy as np
import pandas as pd
# using list
student_data = [
    [100,80,10],
    [90,70,7],
    [80,75,6]
    ]
df = pd.DataFrame(student_data,columns =['iq','marks','package'] )
print(df)

# using dictionary
student_dict = {
    'name':['nitish','ankit','rupesh'],
    'iq':[120,110,100],
    'marks':[90,98,80],
    'package':[10,9,8]
}
df1 = pd.DataFrame(student_dict)
df1 = df1.set_index('name')
print(df1)
# using csv
movie = pd.read_csv('pandas&matplotlib/movies.csv')
print(movie)
ipl = pd.read_csv('pandas&matplotlib/ipl-matches.csv')
print(ipl)

# important attribute
print(movie.shape)
print(ipl.dtypes)
print(movie.index)
print(ipl.columns)
print(df.values)
print(ipl.ndim)

# important dataframe functions()
print(movie.head()) #print 5 row of top
print(ipl.head(3))
print(movie.tail(4)) #print 5 row from below and they are same from series head and tail
print(ipl.sample(5))
print(movie.info())
print(movie.describe())
print(movie.isnull()) # false mean not null, true mean null value
print(movie.isnull().sum()) # tell how many null in column
print(movie.duplicated())
# print(movie.duplicated().sum())
print(df.rename(columns={'marks':'percent'}))

print()

# math functions
print(df.sum()) #sum the columns
print(df.sum(axis=1)) #add the row value
print(df.min())

#selecting cols from dataframe
print(movie['title_x']) #by this we get that single name column
print(movie[['title_x','year_of_release','actors']])
print(ipl[['Team1','Team2','WinningTeam']])

#iloc
print(movie.iloc[0]) # it type is series because it have one column of index 0
print(movie.iloc[5])
print(movie.iloc[0:5])
# we can do fancy indexing too here
print(movie.iloc[[0,4,5]])

#loc
print(df1.loc['nitish'])
print(df1.loc['nitish':'rupesh'])
#slicing with help of iloc by this we get 3 column and row
print(movie.iloc[0:3,0:3])
# with loc
print(movie.loc[0:2,'title_x':'poster_path'])

print()
# filtering of data

# find all the final winners
mask = ipl['MatchNumber'] == 'Final'
new_df = ipl[mask]
print(new_df[['Season','WinningTeam']])

# how many super over finishes have occur
superover = ipl['SuperOver'] == 'Y'
print("Total number of match in which superover played: ",ipl[superover].shape[0]) # shape me 0 jo hai row kitne hai woh batayega

# how many matches csk won in kolkata
print("CSK won match in kolkata: ",ipl[(ipl['City']=='Kolkata')&(ipl['WinningTeam']=='Chennai Super Kings')].shape[0])

# toss winner is match winner in percentage
mask22 = ipl['TossWinner']== ipl['WinningTeam']
win = ipl[mask22].shape[0]
print(win)
totalmatch = ipl.shape[0]
# print(totalmatch)
print((win/totalmatch)*100)

# movie with rating higher than 8
print(movie[(movie['imdb_rating'] > 8) & (movie['imdb_votes'] > 10000)].shape[0])

