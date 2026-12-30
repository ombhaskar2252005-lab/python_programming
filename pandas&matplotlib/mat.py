import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2d plot garph
price = [48000,54000,57000,40000,47000,45000]
year = [2015,2016,2017,2018,2019,2020]
plt.plot(year,price)
plt.show()

batsman = pd.read_csv('pandas&matplotlib/sharma-kohli.csv')
print(batsman)
plt.plot(batsman['index'],batsman['V Kohli'],color ='red',label='Virat Kohli')
plt.plot(batsman['index'],batsman['RG Sharma'], color='blue',label='Rohit Sharma')
plt.title("Rohit sharma Vs Virat kohli") # title of garph
plt.xlabel('Season')
plt.ylabel('Runs')
plt.legend() # batayega ki konsa line kiska hai label ke help se
# plt.grid() # grid line beech wala
plt.show()


# Scatter plot garph 
bat = pd.read_csv('pandas&matplotlib/batter.csv')
print(bat.head(50))
plt.scatter(bat['avg'],bat['strike_rate'])
plt.title("Avg and SR analysis of Top 50 Batsman")
plt.xlabel('Average')
plt.ylabel('Strike Rate')
plt.show()

tips = sns.load_dataset('tips')
plt.scatter(tips['total_bill'],tips['tip'])
# plt.plot(tips['total_bill'],tips['tip'],'o') we can use plot to make scatter garpg also
plt.show()


# bar chart for categorical data.
children = [10,20,15,30,5]
colors = ['red','yellow','green','black','blue']
plt.bar(colors,children) #vertical bar chart
# plt.barh(colors,children,colors='black') #horizontal bar chart
plt.show()
record = pd.read_csv('pandas&matplotlib/batsman_season_record.csv')
# print(record)
# plt.bar(record['batsman'],record['2015'])

#stacked bar chart
plt.bar(record['batsman'],record['2017'],label='2017')
plt.bar(record['batsman'],record['2016'],bottom=record['2017'],label='2016')
plt.bar(record['batsman'],record['2015'],bottom=(record['2016']+ record['2017']),label='2015')
plt.legend()
plt.show()


# histogram plot used for numerical
marks = [20, 30, 35, 40, 45, 50, 55, 60, 65, 70]

plt.hist(marks, bins=5)
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.show()

kohli = pd.read_csv('pandas&matplotlib/vk.csv')
print(kohli)
plt.hist(kohli['batsman_runs'],bins=[0,20,40,60,80,100,120])
plt.show()

# pie chart
data = [97,78,85,22,44]
subjects = ['eng','hindi','math','sst','evs']
plt.pie(data,labels=subjects)
plt.show()

gayle = pd.read_csv('pandas&matplotlib/gayle-175.csv')
plt.pie(gayle['batsman_runs'],labels=gayle['batsman'],autopct='%0.1f%%',explode=[0.1,0.1,0.1,0.1,0.1,0.1])
plt.show()