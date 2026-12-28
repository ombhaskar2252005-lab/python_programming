import numpy as np
import pandas as pd
ipl = pd.read_csv('pandas&matplotlib/deliveries.csv')
print(ipl)
movies = pd.read_csv('pandas&matplotlib/imdb-top-1000.csv')
print(movies)
genres = movies.groupby('Genre')
print(genres.sum())
# find the top 3 genre by total earning
print(genres.sum()['Gross'].sort_values(ascending=False))

# find the genre with highest avg imdb rating
print(genres['IMDB_Rating'].mean().sort_values(ascending=False))

# find the number of movies done by each actor
print(movies.groupby('Star1')['Series_Title'].count())
#length
print(len(movies.groupby('Genre')))

#first it give the first movie in that genre
print(genres.first())
print(genres.last())

print(genres.get_group('Horror'))
print(genres.describe())
print(genres.sample())
print(genres.nunique())

# agg method
print(genres.agg({
    'Runtime':'mean',
    'IMDB_Rating':'mean',
    'No_of_Votes':'sum',
    'Gross':'sum',
    'Metascore':'min'
}))
