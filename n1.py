import numpy as np
list1 =[1,2,3]
print(list1*2)
np_arr1 = np.array([1,2,3])
print(np_arr1*2)
#for 2 dimensional array
np_arr2 = np.array([[1,1,2],[1,3,1]])
print(np_arr2*2)
null_matrix = np.zeros((2,3))
print(null_matrix)
identity_matrix=np.ones((2,3))
print(identity_matrix)
#above 2,3 are the dimensions of matrix
#for constants
const_matrix=np.full((2,3),8)
print("Const_matrix is",const_matrix)
#tensor is matrix inside a matrix
tensor_1=np.array([[[1,2],[3,4]],[[6,5],[8,9]]])
print(tensor_1)