import numpy as np
arr1 = np.arange(6).reshape(2,3)
arr2 = np.arange(3).reshape(1,3)
print(arr1)
print(arr2)
print(arr1 + arr2)

print()

a = np.arange(12).reshape(4,3)
b = np.arange(3)
print(a)
print(b)
print(a+b)

# a = np.arange(12).reshape(3,4)
# b = np.arange(3)
# print(a)
# print(b)
# print(a+b)
""" it will give error because the shape of a is (3,4) 
 and shape of b is (3,) so it will not be able to broadcast the 
 two arrays because the last dimension of a is 4 and last dimension
 of b is 3 so it will not be able to broadcast the two arrays."""

c = np.arange(3).reshape(1,3)
d = np.arange(4).reshape(4,1)
print(c)
print(d)
print(c+d)