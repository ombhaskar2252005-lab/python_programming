# import pandas as pd
# data = {
#     "Name": ["Tarun","Rohit","Suyash"],
#     "Marks": [90,70,95],
#     "Age": [20,21,19]
# }
# df = pd.DataFrame(data)
# print(df)

#Matplotlib
import matplotlib.pyplot as plt
x = [1,2,3,4,5]
y = [5,6,7,8,9]
plt.plot(x,y)
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.title("My first graph")
plt.show()