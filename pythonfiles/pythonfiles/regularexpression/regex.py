import re
text="Hello World,Hello Python, Hello java"
expression="Hello (\w+)"
matches=re.search(expression,text)
if matches:
    print(f"match found: {matches.group()}")
    print(f"group 1: {matches.group(0)}")
    print(f"group: {matches.group(1)}")
    print(f"start index: {matches.start()}")
    print(f"start index: {matches.start(1)}")
    print(f"end index: {matches.end()}")
    print(f"span: {matches.span()}")
