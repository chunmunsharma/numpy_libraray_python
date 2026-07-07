#poisson dist:-> it distributes how many times an event can happen.
# sidharath = lam(number of occurance or rate ), size
#generate a random 1*10 dist for the occurance  2

# from numpy import random
# sharad = random.poisson(lam = 2, size = 10)
# print(sharad)

#visualization of poisson dist.
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.poisson(lam = 2, size = 1000), kde = True)
# plt.show()

#both graph normal and pisson
# use the kdeplot() for share the same axis:->

# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.kdeplot(random.normal(loc = 50, scale = 7, size = 1000), label = "normal")
# sns.kdeplot(random.poisson(lam = 50, size = 1000) , label = "poisson")
# plt.show()

#uniform dist:-> it is only made for probability(p)
# a(lower bound - 0.0) , b(upper bound - 1.0) , size 

# from numpy import random
# sharad = random.uniform(size = (2,3))
# print(sharad)

# visualization of uniform dist:->

# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.uniform(size = 1000), kind = "kde")
# plt.show()

# logistic dist:-> describe the growth it is basically imp in regression and neural network. 
# parameter : loc(mean - 0) , scale(standard deviation - 1) ,size
# 
# draw 2*2 sample with mean at 1 and sd  = 2.0
# from numpy import random
# sharad = random.logistic(loc = 1 , scale = 2, size= (2,3))
# print(sharad) 

# visualization:
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.logistic(size = 1000), kind = "kde")
# plt.show()

#diff in log. or normal : both are same but log dist area is vast and the p and possibility is more than the normal dist.
#diff is see in mean not in scale or size.

# multinomial dist:->
#it is a generalization of binomial dist.
#parameter =  n(number of outcomes  or possibilties) , pvals(list of possibilities or outcomes) , size(shaped of returned array)
# draw out the sample for dice roll
# from numpy import random
# sharad = random.multinomial(n = 6, pvals = [1/6,1/6,1/6,1/6,1/6,1/6])
# print(sharad)

# multinomial samples will not produce a single value:->
#they will produce a one value for each possible value
# visualization
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# outcomes = random.multinomial(n = 100 , pvals=[1/6]*6)
# sns.barplot(x = [ "1","2","3" ,"4" ,"5" ,"6"] , y = outcomes)
# plt.show()


# n*p == lam
# exponential dist:->describe the time till next event that is like failure or sucess
#parameter = scale(inverse of rate(like see (lam) poisson dist.)) , size

# here we will draw a sampe for exp dist. with 2.0 scale and 2*3 size
# from numpy import random
# sharad = random.exponential(scale = 2, size =(2,3))
# print(sharad)

# #visualization of exp. 
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.exponential(size = 1000), kind = "kde")
# plt.show()


# diff b/w poisson:-> it tells  for how much time  period an event should be occur
# and exp :-> it tells the time b/w two events.

# chi square dist:-> used for basically to verify the hypothesis.
# parameter = df(degree of freedom) , size
# sample for chi squared dist with df 2 with size 2*3
# from numpy import random
# sharad = random.chisquare(df = 2, size =(2,3))
# print(sharad)

#visualization:
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.chisquare(df = 1, size = 1000) , kind = "kde")
# plt.show()

# rayleigh dist: used in signal processing
#parameter = scale(sd) = how flat the dist  is = 1.0(default value) , size
# sample  for R1 with scale of 2.0 with size of 2*3
# from numpy import random
# sharad = random.rayleigh(scale = 2, size=(2,3))
# print(sharad)


# visualize
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.rayleigh(scale = 1, size = 1000),kind = "kde")
# plt.show()

# pareto dist:->  80:20 ratio.(20% factore cause 80% outcomes or result )
# # parameter = a(shape) ,size
# from numpy import random
# sharad = random.pareto(a = 2, size = (2,3))
# print(sharad)

#visualization

# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sns.displot(random.pareto(a = 2, size = 1000),kind = "hist")
# plt.show()

#Zipf dist:-> its destination is like - common words in english has occurs 1/5 time as of the most hindi words
# parameter = a(dist parameter) , size
#sample for zipf dist with a as 2 with size 2*3
# from  numpy import random
# sharad = random.zipf(a = 2, size = (2,3))
# print(sharad)

#visual:
# from numpy import random
# import matplotlib.pyplot as plt
# import seaborn as sns
# sharad = random.zipf(a = 2, size = 1000)
# sns.displot(sharad[sharad <10] , kde = False)
# plt.show()