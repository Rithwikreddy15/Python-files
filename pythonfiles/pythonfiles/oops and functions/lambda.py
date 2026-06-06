add = lambda x, y: x + y
print("Addition:", add(5, 3))

#  square
square = lambda x: x * x
print("Square of 4:", square(4))

#list comprehesions
from math import sqrt
items=[1,2,3,4,5]
print([(x*x,sqrt(x)) for x in items if x%2==0])
