import numpy as np 
import pandas as pd
import seaborn as sns
df = sns.load_dataset('tips')
print(df.head())
print(df.groupby(['sex','smoker'])[['total_bill']].mean().unstack())

print()
#pivot table
print(df.pivot_table(index = 'sex',columns='smoker',values='total_bill'))
# with aggfunction
print(df.pivot_table(index = 'sex',columns='smoker',values='total_bill',aggfunc='count'))
print()
print(df.pivot_table(
    index='sex',
    columns='smoker',
    values=df.select_dtypes(include='number').columns,
    aggfunc='mean'
))
print()
# multidimensional
print(df.pivot_table(index=['sex','smoker'],columns=['day','time'],values='total_bill'))

# margins
print(df.pivot_table(index='sex',columns='smoker',
values=df.select_dtypes(include='number').columns,aggfunc='sum',margins=True))

#plotting graph
expense = pd.read_csv('pandas&matplotlib/expense_data.csv')
print(expense)
print(expense['Category'].value_counts())
# print(expense.info())
datetime = pd.to_datetime(expense['Date']) # converted object(string) to datetime value
print(datetime)
expense['Date'] = datetime
# print(expense.info()) in this date is become in datetime value
expense['month'] = expense['Date'].dt.month_name()
print(expense) # now there will be month column
