# Example 1: Simple counter with while loop
i = 1
print("Example 1: Counting from 1 to 5")
while i <= 5:
    print(i)
    i += 1

# Example 2: Iterating through a tuple with while loop
my_tuple = (10, 20, 30, 40, 50)
i = 0
print("\nExample 2: Iterating tuple")
while i < len(my_tuple):
    print(f"Tuple[{i}] = {my_tuple[i]}")
    i += 1

# Example 3: Iterating through a set with while loop
my_set = {1, 2, 3, 4, 5}
set_list = list(my_set)  # convert to list for indexing
i = 0
print("\nExample 3: Iterating set")
while i < len(set_list):
    print(set_list[i])
    i += 1
