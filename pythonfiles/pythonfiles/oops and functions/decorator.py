def outer_function(f):
    def wrapper():
        f()
    return wrapper

@outer_function
def inner_function():
    print("wrapped inside outer function")
    
inner_function()