import re
text="""9876
Hello World,
@@@@Hello Python
1234"""

expression="[A-Za-z ]+"
matching_text=re.findall(expression,text)
if matching_text:
    print(f"{text} matches the expression {expression} ")
print(matching_text)



import re
strlist=["jest","jeft","feft","temp","jeft","cept"]
resultlist=[]
expression="[j]+"
for str in strlist:
    
    if(re.match(expression,str)):
        resultlist.append(str)
        print(resultlist)
        
    