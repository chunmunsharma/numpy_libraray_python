# matplotlib(pyplot) seaborn
#seaborn is a library that uses matplotlib underneath to plot graph i.e. pyplot
# distplot :-  
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot([0,1,2,3,4,5])
# plt.show()
# plotting a displot without  the histogram.
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot([1,10,30,23,5],kind= "hist")
# plt.show()

#normal(gaussian ) distribution
# ||random.normal() :-> loc(mean), scale(standard deviation), size()
# we are generating a random normal distribution of sixe:-
# from numpy import random
# sharad = random.normal(size=(2,3))
# print(sharad)
# here we will generate a random normal dist of size 2*3 with loc(mean) at 1 and scale(standard deviation) 
# from numpy import random
# sharad = random.normal(size = (2,4),loc =1,scale=2)
# print(sharad)

# visualization of normal distribution
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.normal(size = 1000), kind = "kde" )
# plt.show()
# # the curve of a normal dist is also called the bell curve.














