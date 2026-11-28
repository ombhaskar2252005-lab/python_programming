#this all are function to create array
import numpy as np
a = np.array([1,2,3])
print(a)
print("2d array")
b = np.array([[1,4,5],[6,8,9]])
print(b)
print(b.shape)
print()
print("3d array")
c= np.array([[[1,2],[5,7],[8,1]]])
print(c)
print(c.shape)
print(c.dtype)
#dtype
arr = np.array([1,2,3],dtype = float) #integer converted into float
print("float: ", arr) 
# arrange and reshape
arr1 = np.arange(1,11)
print(arr1)
print()
arr2 = np.arange(1,21,4)
print(arr2)
array1 = np.arange(1,11).reshape(5,2)
#so in reshape we should put the number which is multiple of 10
print(array1)
#np.ones and np.zeros
one = np.ones(4)
print(one)
a2d = np.ones((3,3))
print(a2d)
zero = np.zeros(5)
print(zero)
zero2d = np.zeros(((2,2,4))) #3d
print(zero2d)
#random
rand= np.random.random((3,4))
print(rand)
#linspace
lin = np.linspace(-10,10,10)
print(lin)
#identity
identity = np.identity(3)
print(identity)