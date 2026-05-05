#array slicing
import numpy as np
arr_1=np.array([9,8,3,4,10,6])
print(arr_1[0:1])
print(arr_1[0:4:2])
#accessing 2d arrays
arr_2=np.array([[8,10,3],[4,7,2]])
print(arr_2[0,2])
#1st row is 0
#to access whole row and column,
print(arr_2[0])
print(arr_2[:,1])
#sorting
print("sorted 1d array is ",np.sort(arr_1))
#sorting 2d array by column(like radix sort)
print("sorted 2d array is",np.sort(arr_2,axis=0))
#by row
print("sorted 2d array is",np.sort(arr_2,axis=1))
