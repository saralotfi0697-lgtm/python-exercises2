names = ["ali", "sara", "reza", "maryam", "nima"]
c=map(lambda x:x.title(), names)
print(list(c))
d=filter(lambda x:len(x)>4 , names)
print(list(d))
from functools import reduce
names = ["ali", "sara", "reza", "maryam", "nima"]
f=list(map(lambda x:len(x) , names))
e=reduce(lambda x,y : x+y  , f)
print(e)