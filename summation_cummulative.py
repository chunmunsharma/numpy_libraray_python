# #summation :-> difference =addition  happens between 2 arguments and summation happens between over n elements.

# #adding the 2 array.

# import numpy as np
# sharad1 = np.array([1,2,3])
# sharad2 = np.array([5,6,7])
# sharad_new = np.add(sharad1 , sharad2)
# print(sharad_new)

# #summation:
# import numpy as np
# sharad1 = np.array([1,2,3])
# sharad2 = np.array([5,6,7])
# sharad_new = np.sum([sharad1 , sharad2])
# print(sharad_new)

# # summation over at the axis :->
# import numpy as np
# sharad1 = np.array([1,2,3])
# sharad2 = np.array([5,6,7])
# sharad_new = np.sum([sharad1 , sharad2] , axis = 1)
# print(sharad_new)

# # cummulative:-> means partially adding the element in array .
# # example :->[1,2,3,4] would be [ 1,1+2 , 1+2+3]
# import numpy as np
# sharad1 = np.array([1,2,3])

# sharad_new = np.cumsum(sharad1)
# print(sharad_new)