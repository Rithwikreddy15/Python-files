try:
    list=[10,20,30,40]
    print(list[10])
except Exception:
    print("something error")
else:
    print("something else")
finally:
    print("execution completed")
    
list=[10,20,30,40]
try:
    index=int(input("enter the index"))
    divisor=int(input("enter the divisor"))