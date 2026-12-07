# LeetCode 27 - Remove Element

write = 0
for read in range(len(nums)):
    if nums[read] != val:
        nums[write] = nums[read]
        write += 1
return write


#LeetCode 283 - Move Zeroes

write = 0
for read in range(len(nums)):
    if nums[read] != 0:
        nums[write] = nums[read]
        write += 1
for i in range(write, len(nums)):
    nums[i] = 0

    