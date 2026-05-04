import numpy as np
mat1= np.array([[1,2,3],[3,4,5]])#two dimensional array of shape 2*2
print(mat1)
#to reshape
reshaped = mat1.reshape((3,2))
print(reshaped)
#to flatten(change to 1d matrix)
one_d=reshaped.flatten()
print(one_d)
#for Transpose
transpose_mat=mat1.T
print(transpose_mat)