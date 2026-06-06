import re
text="""Hello World,
@@@@Hello Python"""

# text="""@@Hello World,
# @@@@Hello Python"""

expression="[A-Za-z ]+"
matching_text=re.match(expression,text)
if matching_text:
    print(f"{text} matches the expression {expression} ")
print(matching_text)