import math

def jump_search(arr, key):
    n = len(arr)
    step = int(math.sqrt(n))
    prev = 0
    

    #jump
    while arr[min(step, n) - 1] < key:
        prev = step
        step += int(math.sqrt(n))
        if prev >= n:
            return -1

    #searching
    for i in range(prev, min(step, n)):
        if arr[i] == key:
            return i
    return -1

arr = [12 ,23, 34, 45, 90, 190, 200]
key = 90
index = jump_search(arr, key)
print("Found at index:", index)
