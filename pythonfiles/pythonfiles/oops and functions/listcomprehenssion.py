#list comprehesions
from math import sqrt
items=[1,2,3,4,5]
print([(x*x,sqrt(x)) for x in items if x%2==0])


products=["smart phone","laptop","smart watch","bluetooth"]
result=[product.upper() for product in products if product.startswith('s')]
print(result)