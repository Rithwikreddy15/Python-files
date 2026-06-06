a=10
b=20
c=30
print(a>b and a>c)
print(a>b or a>c)


a=10
b=20
print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)
print(a<<3)
print(a>>3)



# Average of numbers
numbers = [10, 20, 30, 40, 50]
avg = sum(numbers) / len(numbers)
print("Average:", avg)

#  len
print("Length of list:", len(numbers))

#  Using type
print("Type of numbers:", type(numbers))
print("Type of avg:", type(avg))

# User input
name = input("Enter your name: ")
print("Hello,", name)

# Using range()
print("Numbers from 0 to 4:")
for i in range(5):
    print(i)

#  Range 
print("Even numbers from 2 to 10:")
for i in range(2, 11, 2):
    print(i)

# loop
i = 0
print("While loop counting:")
while i < 5:
    print(i)
    i += 1
