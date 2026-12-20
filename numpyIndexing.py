# indexing in numpy
import numpy as np
a1 = np.arange(10)
a2=np.arange(12).reshape(3,4) #2d aray
a3 = np.arange(8).reshape(2,2,2) #3d array
print(a1)
print(a2)
print(a3)
print(a1[-1]) # last element
print(a2[2,3]) # element at row 3, column 4
print(a3[0,1,0]) # element at matrix 1, row 2, column 1
print(a3[1,1,0]) # 2nd matrix, row 2, column 1
 
#Slicing
print(a1[2:5]) # elements from index 2 to 4
print(a2[0,:]) # first row will be printed
print(a2[:,2]) # third column will be printed
print(a2[::2,::3]) #print the corner element in alternate rows and columns
print(a2[:2,1:])

print()

#3d array slicing
threeD = np.arange(27).reshape(3,3,3)
print(threeD)
print()
print("It is the second 3x3 matrix:")
print(threeD[1])
print("It will print the first and second matrix of 3d array:")
print(threeD[::2])
print("it print the second column of second matrix of 3d array:")
print(threeD[1,:,1])
print(threeD[2,1:,1:])