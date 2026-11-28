import numpy as np
a1 = np.arange(10)
a2 = np.arange(12,dtype=float).reshape(3,4)
a3 = np.arange(8).reshape(2,2,2)
#ndim - number of dimension
print(a1.ndim)
#shape - from how many row col in array
print(a2.shape)
#size - how many element in array
print(a3.size)
#itemsize - how many space taken by array in byte
print(a3.itemsize)
#nbytes - total memory occupy by all array elements
print(a1.nbytes)
#dtype - tell about the data type of array
print(a1.dtype)
print(a2.dtype)
print(a3.dtype)

#changing datatype
newarr=a2.astype(int)
print(newarr.dtype)
