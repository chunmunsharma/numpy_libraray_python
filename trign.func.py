# # #trig func :- numpy provides the ufunc line sin() , cos() , tan()  that takes values in raidan and produce the corresponding sin , cos , tan.
# # import numpy as np
# # sharad = np.sin(np.pi/2)
# # print(sharad)

# # import numpy as np
# # sharad = np.array([np.pi/2 , np.pi/3 , np.pi/4 , np.pi/6])
# # sharad_new = np.sin(sharad)
# # print(sharad_new)

# # # all trig func takes radian as a parameter
# # # radians = pi/180degree value.

# # # convert   all the arrays to radian 
# # import numpy as np
# # Sharad = np.array([90,120,270,370])
# # sharadnew = np.deg2rad(Sharad)
# # print(sharadnew)
 
# # # convert radians into degree
# # import numpy as np
# # sharad = np.array([np.pi/2 , np.pi , 1.5*np.pi , 2*np.pi])
# # sharadnew = np.rad2deg(sharad)
# # print(sharadnew)

# # # find the angles : - use of arcsin() , arccos() and arctan() it takes values in radians and produce the corresponding sin , cos and tan.

# # import numpy as np
# # sharad = np.arcsin(1.0)
# # print(sharad)

# # # angles of each value in array:
# # import numpy as np
# # sharad = np.array([1,-1,0.1])
# # sharadnew = np.arcsin(sharad)
# # print(sharadnew)

# #find the hypotaneous using the pythagorous thrm in numpy
# # 4 base and 3 perpendicular.
# # import numpy as np
# # base = 3
# # prep = 4
# # sharad = np.hypot(base, prep)
# # print(sharad)

# # hyperbolic func  sinh() , cosh() , tanh() takes the value in radians and produce corresp. sinh , cosh , tanh values.
# import numpy as np
# sharad = np.sinh(np.pi/2)
# print(sharad)

# # in the array:-
# import numpy as np
# sharad = np.array([np.pi/2 , np.pi/3 , np.pi/4 , np.pi/6])
# sharadnew = np.cosh(sharad)
# print(sharadnew)

# # find the angles. 

# import numpy as np
# sharad = np.array([1,-1,0,10])
# sharadnew = np.arcsin(sharad)
# print(sharadnew)

#set := collection of objects.
# import numpy as np
# sharad = np.array([1,12,3,1,1,1,1,1])
# sharad1 = np.unique(sharad)
# print(sharad1)

# import numpy as np
# s1 = np.array([1,2,3,4])
# s2 = np.array([2,3,4,5])
# sharadnew = np.union1d(s1 , s2)
# print(sharadnew)


# import numpy as np
# s1 = np.array([1,2,3,4])
# s2 = np.array([2,3,4,5])
# sharadnew = np.intersect1d(s1 , s2 , assume_unique = True)
# print(sharadnew)

# import numpy as np
# s1 = np.array([1,2,3,4])
# s2 = np.array([2,3,4,5])
# sharadnew = np.setdiff1d(s1 , s2)
# print(sharadnew)

# # not present in both
# import numpy as np
# s1 = np.array([1,2,3,4])
# s2 = np.array([2,3,4,5])
# sharadnew = np.setxor1d(s1 , s2)
# print(sharadnew)
