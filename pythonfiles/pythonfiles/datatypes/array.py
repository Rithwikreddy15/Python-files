import array as arr
int_arr=arr.array('i',[1,2,3,4,5])
for i in int_arr:
    print(i)
    
t=(1,2,3,4,5)
print(t)

#using format specifier
t=(1,2,3,4,'5','six',7.0, False)
print("%d %d %d %d %s %s %.2f %s" %(t[0],t[1],t[2],t[3],t[4],t[5],t[6],t[7]))