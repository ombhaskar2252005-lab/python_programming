import numpy as np
arr = np.arange(4).reshape(2,2)
arr1 = np.arange(0,7,2).reshape(2,2) #2d array
#arr2= np.arange(1,13).reshape(2,2,3) #3d array
print(arr)

# 1. Arithmetic / Scalar operation
print(arr+arr1) 

#2. Comparison/relational Operation
print(arr1==2)

#3. Vector 
result = arr*2
print(result)
result1= arr1**2
print(result1)
print(arr1/2)