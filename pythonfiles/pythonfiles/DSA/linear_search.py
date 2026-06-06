import array as a 
numbers = a.array('i',[12,23,34,45,90,190,200]) 
key = 45
found = False

for i in numbers:
    if i == key:
        found = True
        break 


if found:
    print("Element found")
else:
    print("Not found")