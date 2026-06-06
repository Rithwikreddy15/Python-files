import os
file="myfile.txt"

if os.path.exists(file):
    print("file.exists")
    

try:
    f=open(file,'r')
    print(f.read())
    
except FileNotFoundError:
    print("file not found")
    
finally:
    print("file operation completed")
if os.path.exists(file):
    print("file.exists")
    
    
    
    