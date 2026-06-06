    
for i in range(1,10):
    for j in range(1,i+1):
        print(i,end='')
    print()

for i in range(1,10):
    if i==5:
        break
    print(i)
else:
    print("done")
    
for i in range(1,10):
    if i==5:
        continue
    print(i)
else:
    print("done")