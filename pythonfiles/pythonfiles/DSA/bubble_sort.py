import array as a 
nums = a.array('i', [64, 34, 25, 12, 22, 11, 90])
n = len(nums)


for i in range(n):
    for j in range(0, n - i - 1):
        if nums[j] > nums[j + 1]:

            nums[j], nums[j + 1] = nums[j + 1], nums[j]

print("Sorted array:", nums)