# ufuncs = stands for universal function and they are actually numpy functions that opertaes on the nd array objects.
# ufunc also takes additional arguments like where, dtype, out
# vectorization :-. converting the iteratve statements into a vector based statement.
# vector based statement
# example without ufunc , here we will use python in built zip()
# x = [1,2,3,4]
# y = [5,6,7,8]
# z =[]
# for i , j in zip(x,y):
#     z.append(i+j)
# print(z)

# now we use add() function
# import numpy as np
# x = [1,2,3,4]
# y = [5,6,7,8]
# z = np.add(x,y)
# print(z)

# to create your own ufunc , you have to define a function, like you do in normal function in python, then you add it to the numpy function with frompyfunc() method.
# arguments  of frompyfunc() : function, inputs, outputs
# create your own ufunc for addition:
# import numpy as np
# def myadd(x,y):
#     return x+y
# myadd = np.frompyfunc(myadd, 2,1)
# print(myadd([1,2,3,4],[5,6,7,8]))

# check is this function in ufunc or not:
# import numpy as np
# print(type(np.add))

# # concatenation:
# import numpy as np
# print(type(np.concatenate))

# # use an if statement to check if the function is a ufunc or not:
# import numpy as np
# if type(np.add) == np.ufunc:
#     print("yes , this function is ufunc")
# else:
#     print("this function is not ufunc")


# arithmetic  ufunc : add , sub, multiply, divide :
# by using ufunc additional arguments like where, dtype , and out
# use add()

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.add(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.subtract(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.multiply(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.divide(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.power(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.mod(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.remainder(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.divmod(sharad1, sharad2)
# print(sharad_new)

# import numpy as np
# sharad1 = np.array([10,11,12,13,14,15])
# sharad2 = np.array([1,2,4,5,6,7])
# sharad_new = np.absolute(sharad1, sharad2)
# print(sharad_new)
