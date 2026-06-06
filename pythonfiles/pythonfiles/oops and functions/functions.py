def greet():
    print("hello!")
    
greet()

def greet(name,city="mumbai"):
    return f"Hello",{name} welcome to {city}"
message=greet("prasad")
print(message)