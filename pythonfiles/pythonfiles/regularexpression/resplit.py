import re
text="Hello World,Hello Python, Hello java"
expression=":"
resultlist=re.split(expression,text)

for result in resultlist:
    print(result.strip().upper())
    
    
    
# import re
# text="Hello World,Hello Python, Hello java"
# textlist=text.split(",")
# for text in textlist:
#     print(text.split().upper())