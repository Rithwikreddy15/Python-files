for i in range(1,5):
    print(i)
else:
    print("loop is done")
    
list=["apple","banana","cheery"]
for item in list:
    print(item)
    
i=1
while(i<=10):
    print(i)
    i+2
    
list=["apple","banana","cherry"]
i=0
while(i<len(list)):
    print(list[i])
    i+=1
else:
    print("loop is done")
    
for i in range(1,10):
    for j in range(1,i+1):
        print(i,end='')
    print()
    