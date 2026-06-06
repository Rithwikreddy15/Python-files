import array as a
numbers=a.array('i',[10,20,30,40,50])
# print(numbers)

# for i in numbers:
#     print(i)
    
# for i in range(0,4):
#     print(numbers[i])
    
# #inserting in array
position=0    
numbers.insert(position,60)

for i in numbers:
    print(i)
    
    
numbers.extend((70,))

numbers.append(90)

numbers.reverse()

numbers.remove(90)

numbers.clear()
