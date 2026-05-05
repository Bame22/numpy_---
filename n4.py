import numpy as np
arr_1=np.array([1,2,3,4,5,6,7,8,9,10])
#filtering
even=arr_1[arr_1%2==0]
print(even)
condn=arr_1>2
print(arr_1[condn])
#where
where=np.where(arr_1>2)
print(np.where(arr_1>2))#position
print(arr_1[where])#value
#for multiple conditions
where=np.where(arr_1>2,arr_1*1,arr_1*0)
print(where)#value
