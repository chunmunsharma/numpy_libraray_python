# # rounding decimal :-> there are 5 ways of rounding  off the decimal in numpy:-> truncation, fix, rounding, floor, cell.

# # truncation : trunc() and fix()
# # here we are truncating the below array.these commands return the float no. and return closest to zero.

# import numpy as np
# sharad = np.trunc([-3.16666 , 3.66667])
# print(sharad)

# #rounding:->the around() func increments preceding digit or decimal by nearest to 1: if n>5 = 1 , n<5 =0.
# import numpy as np
# sharad = np.around([-3.16666 , 3.51667])
# print(sharad)

# # floor() :-> round off decimals to the lower integer.
# import numpy as np
# sharad = np.floor([-3.66666 , 3.66667])
# print(sharad)

# # ceil:-> round off decimals to the upper integer 
# import numpy as np
# sharad = np.ceil([-3.96666 , 3.66667])
# print(sharad)

# # 1.5 and 2.5 both are around 2.
# import numpy as np
# sharad = np.around([1.5 , 2.5])
# print(sharad)

# import numpy as np
# arr = np.array([1.5 , 2.5 , 3.456 , 123.45])
# print(np.around(arr, decimals = 2))



