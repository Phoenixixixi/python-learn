import numpy as np

matriks = np.array([[1,2,3], [4,5,6], [7,8,9]])
print(matriks)

# before using numpy
#
var_mat = [[5, 0], [1, -2]]

#create new array
#
def_mat = [[0 for j in range(2)] for i in range(2)]
for i in range(len(var_mat)):
    for j in range(len(var_mat[i])):
        def_mat[i][j] = var_mat[i][j]*2

print(def_mat)

#after using numpy
var_mat_num = np.array([[5, 0], [1, -2]])

result = var_mat_num * 2

print(result)
