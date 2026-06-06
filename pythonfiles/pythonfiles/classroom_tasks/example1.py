print(type(123))
print(type(3.14))
print(type("hello,world!"))
a=10
print(type(a))
b="helloworld"
print(type(b))

h=True
print(type(h))



#demonstration of variable and constant
#variable
name = "Prasad"
print(name)
age = 30
print(age)
#constant
PI = 3.14
print(PI)
GRAVITY = 9.8
print(GRAVITY)

#given the unit price, tax per unit in % form and total no of units, calculate the total cost of the purchase
unit_price = 100
tax_per_unit = 0.05
total_units = 1
total_cost = (unit_price + unit_price * tax_per_unit) * total_units
#print(total_cost)
#print(f"The total cost of the purchase is: {total_cost}")
print("The total cost of the purchase is: " + str(total_cost))

#given the unit price, tax per unit in % form and total no of units, calculate the total cost of the purchase
unit_price = float(input('Enter the unit price: '))  # Convert input to float
tax_per_unit = float(input('Enter the tax per unit in %: ')) / 100
total_units = int(input('Enter the total number of units: '))  # Convert input to integer
total_cost = (unit_price + unit_price * tax_per_unit) * total_units
#print(total_cost)
#print(f"The total cost of the purchase is: {total_cost}")
print("The total cost of the purchase is: " + str(total_cost))