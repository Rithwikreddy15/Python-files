list=["physics","maths","hindi","english"]
print(list*2)
print(list[0])
print(list[1:4])

for i in list:
    print(i)
    
    
for i in range(len(list)-1,-1,-1):
    print(list[i])
    
list=["physics","maths","hindi","english"]   
print(list.count("physics"))
print(list.index('maths'))
list.append(["telugu"])
print(list)