# LeetCode 27 - Remove Element

write = 0
for read in range(len(nums)):
    if nums[read] != val:
        nums[write] = nums[read]
        write += 1
return write


# LeetCode 283 - Move Zeroes

write = 0

for read in range(len(nums)):
    if nums[read] != 0:
        nums[write] = nums[read]
        write += 1

for i in range(write, len(nums)):
    nums[i] = 0


# LeetCode 11 - Container With Most Water

left = 0
right = len(height) - 1
max_area = 0

while left < right:
    width = right - left
    current_area = min(height[left], height[right]) * width
    max_area = max(current_area, max_area)

    if height[left] < height[right]:
        left += 1     
    else:
        right -= 1

return max_area

