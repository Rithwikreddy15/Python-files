import array as a

nums = a.array('i', [12,23,34,45,90,190,200])
key = 34

#sorting
n = len(nums)
for i in range(n):
    for j in range(0, n - i - 1):
        if nums[j] > nums[j + 1]:
            # Swap
            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print("Sorted Array:", nums)

#now binary searching
low = 0
high = len(nums) - 1
found_at = -1

while low <= high:
    mid = (low + high) // 2
    
    if nums[mid] == key:
        found_at = mid
        break
    elif nums[mid] < key:
        low = mid + 1
    else:
        high = mid - 1

if found_at != -1:
    print(f"Success! {key} found at index {found_at}")
else:
    print("Element not in the list")
