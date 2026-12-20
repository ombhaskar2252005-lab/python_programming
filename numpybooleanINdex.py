import numpy as np
# arr = np.random.randint(1,30,12).reshape(3,4)
arr = np.arange(1,13).reshape(3,4)
print(arr)
print(arr>5) # boolean indexing
print(arr[arr>5]) #it will return the elements greater than 5 or it will use in filtering data
print("EVEN NUMBER: ", arr[arr%2 ==0])
print(arr[(arr>6) & (arr<10)])