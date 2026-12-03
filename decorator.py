"""def show_start_end(func):
    def wrapper(*args,**kwargs):
        print('start')
        a=func(*args,**kwargs)
        print('end')
        return a
    return wrapper
@show_start_end
def add(a,b):
    return a+b
print(add(3,9))

count = 0

def add_one():
    global count
    count = count + 1
add_one()
add_one()
add_one()
print(count)

total=0
def add_to_total(n):
    global total
    total=total+n
add_to_total(1)
add_to_total(2)
add_to_total(3)
print(total)

created=0
class Student:
    def __init__(self , name):
        self.name=name
        global created
        created+=1

s=Student('sara')
s=Student('reza')
s=Student('amir')
print(created)"""

square=lambda a:a*a
print(square(4))
is_even=lambda a:a%2==0
print(is_even(3))

names = ['sara', 'ali', 'reza', 'amir']
print(sorted(names, key=lambda x: len(x)))
print(sorted(names,key=lambda x:x[-1]))