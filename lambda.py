is_even=lambda a:a%2==0
print(is_even(9))
names=['sara','zahra','nima','reza','amir']
l=lambda x:len(x)
m=lambda x:x.upper()
print(sorted(names , key=l))
up=map(m , names)
print(list(up))
f=lambda x:len(x)>4
lens=filter(f , names)
print(list(lens))
result=filter(lambda x:x[0]=='a'.lower() , names)
print(list(result))
from operator import itemgetter
students=[('sara',20),('nima',18),('reza',22)]
print(sorted(students,key=itemgetter(1),reverse=True))
from functools import reduce
nums=[1,2,3,4]
zarb=reduce(lambda a , b:a*b , nums)
print(zarb)
b=reduce(lambda a , b:a if a>b else b , nums)
print(b)