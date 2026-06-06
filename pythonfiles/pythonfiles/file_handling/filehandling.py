#file writing
f=open('myfile.txt','w')
f.write('\nadding more lines in file')
f.close

#file append
f=open('myfile.txt','a')
f.write('\nadding more lines in file')
f.close

#file reading
f=open('myfile.txt','r')
print(f.read())
f.close()


