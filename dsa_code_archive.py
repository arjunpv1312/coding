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


# LeetCode 15 - 3Sum

nums.sort()

result = []

n = len(nums)

for i in range(n - 2):

    if i > 0 and nums[i] == nums[i - 1]:
        continue

    left = i + 1
    right = n - 1

    while left < right:

        total = nums[i] + nums[left] + nums[right]

        if total < 0:
            left += 1

        elif total > 0:
            right -= 1

        else:

            result.append([
                nums[i],
                nums[left],
                nums[right]
            ])

            left += 1
            right -= 1

            while left < right and nums[left] == nums[left - 1]:
                left += 1

            while left < right and nums[right] == nums[right + 1]:
                right -= 1

return result


# LeetCode 42 - Trapping Rain Water

left = 0
right = len(height) - 1

left_max = 0
right_max = 0

water = 0

while left < right:

    if height[left] < height[right]:

        if height[left] >= left_max:
            left_max = height[left]
        else:
            water += left_max - height[left]

        left += 1

    else:

        if height[right] >= right_max:
            right_max = height[right]
        else:
            water += right_max - height[right]

        right -= 1

return water


# LeetCode 121 - Best Time to Buy and Sell Stock

min_price = prices[0]
max_profit = 0

for price in prices:

    min_price = min(min_price, price)

    current_profit = price - min_price

    max_profit = max(max_profit, current_profit)

return max_profit


# LeetCode 56 - Merge Intervals

intervals.sort()

result = [intervals[0]]

for current in intervals[1:]:

    last = result[-1]

    if current[0] <= last[-1]:

        result[-1][1] = max(
            result[-1][1],
            current[1]
        )

    else:

        result.append([
            current[0],
            current[-1]
        ])

return result


# LeetCode 57 - Insert Interval

result = []

for interval in intervals:

    if interval[1] < newInterval[0]:

        result.append(interval)

    elif interval[0] > newInterval[1]:

        result.append(newInterval)

        newInterval = interval

    else:

        newInterval[0] = min(
            newInterval[0],
            interval[0]
        )

        newInterval[1] = max(
            newInterval[1],
            interval[1]
        )

result.append(newInterval)

return result


# LeetCode 435 - Non-overlapping Intervals

intervals.sort()

removed = 0

prev_end = intervals[0][1]

for interval in intervals[1:]:

    if interval[0] < prev_end:

        removed += 1

        prev_end = min(
            prev_end,
            interval[1]
        )

    else:

        prev_end = interval[1]

return removed


# LeetCode 452 - Minimum Number of Arrows to Burst Balloons

points.sort(key=lambda x: x[1])

arrows = 1

arrow_position = points[0][1]

for point in points[1:]:

    if point[0] > arrow_position:

        arrows += 1

        arrow_position = point[1]

return arrows


# LeetCode 763 - Partition Labels

last_occurrence = {}

for i in range(len(s)):
    last_occurrence[s[i]] = i

partition_start = 0
partition_end = 0

result = []

for i in range(len(s)):

    partition_end = max(
        partition_end,
        last_occurrence[s[i]]
    )

    if i == partition_end:

        length = (
            partition_end
            - partition_start
        ) + 1

        result.append(length)

        partition_start = i + 1

return result


# LeetCode 55 - Jump Game

max_reach = 0

for i in range(len(nums)):

    if i > max_reach:
        return False

    max_reach = max(
        max_reach,
        i + nums[i]
    )

return True


# LeetCode 45 - Jump Game II

jumps = 0
current_end = 0
farthest = 0

for i in range(len(nums) - 1):

    farthest = max(
        farthest,
        i + nums[i]
    )

    if i == current_end:

        jumps += 1

        current_end = farthest

return jumps


# LeetCode 134 - Gas Station

total = 0
tank = 0
start = 0

for i in range(len(gas)):

    gain = gas[i] - cost[i]

    total += gain

    tank += gain

    if tank < 0:

        start = i + 1

        tank = 0

if total < 0:
    return -1

return start


# LeetCode 135 - Candy

n = len(ratings)

candy = [1] * n

for i in range(1, n):

    if ratings[i] > ratings[i - 1]:

        candy[i] = candy[i - 1] + 1

for i in range(n - 2, -1, -1):

    if ratings[i] > ratings[i + 1]:

        candy[i] = max(
            candy[i],
            candy[i + 1] + 1
        )

return sum(candy)


# LeetCode 846 - Hand of Straights

from collections import Counter

counter = Counter(hand)

hand.sort()

if len(hand) % groupSize != 0:
    return False

for card in hand:

    if counter[card] > 0:

        for next_card in range(card, card + groupSize):

            if (
                next_card not in counter
                or counter[next_card] == 0
            ):
                return False

            counter[next_card] -= 1

return True


# LeetCode 1899 - Merge Triplets to Form Target Triplet

found = set()

for triplet in triplets:

    if (
        triplet[0] > target[0]
        or triplet[1] > target[1]
        or triplet[2] > target[2]
    ):
        continue

    for i in range(3):

        if triplet[i] == target[i]:
            found.add(i)

return len(found) == 3


# LeetCode 678 - Valid Parenthesis String

min_open = 0
max_open = 0

for ch in s:
    if ch == '(':
        min_open += 1
        max_open += 1
    elif ch == ')':
        min_open -= 1
        max_open -= 1
    else:
        min_open -= 1
        max_open += 1

    if max_open < 0:
        return False

    min_open = max(0, min_open)

return min_open == 0


# LeetCode 881 - Boats to Save People

people.sort()
left = 0
right = len(people) - 1
boat = 0

while left <= right:
    if people[left] + people[right] <= limit:
        left += 1

    right -= 1
    boat += 1

return boat


# LeetCode 704 - Binary Search

left = 0
right = len(nums) - 1
while left <= right:
    mid = (left + right) // 2
    if target == nums[mid]:
        return mid
    elif target < nums[mid]:
        right=mid-1
    else:
        left=mid+1
return -1


# LeetCode 35 - Search Insert Position

left = 0
right = len(nums) - 1
while left <= right:
    mid = (left + right) // 2
    if target == nums[mid]:
        return mid
    elif target < nums[mid]:
        right = mid - 1
    else:
        left = mid + 1

return left


# LeetCode 34 - Find First and Last Position of Element in Sorted Array

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # Find first occurrence
        left = 0
        right = len(nums) - 1
        first = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                first = mid
                right = mid - 1
            elif target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1

        # Find last occurrence
        left = 0
        right = len(nums) - 1
        last = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                last = mid
                left = mid + 1
            elif target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1

        return [first, last]


# LeetCode 33 - Search in Rotated Sorted Array

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            # Case 1: Left half is sorted
            if nums[left] <= nums[mid]:

                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            # Case 2: Right half is sorted
            else:

                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


# LeetCode 81 - Search in Rotated Sorted Array II

left = 0
right = len(nums) - 1

while left <= right:
    mid = (left + right) // 2

    if nums[mid] == target:
        return True

    if nums[left] == nums[mid] == nums[right]:
        left += 1
        right -= 1
        continue

    if nums[left] <= nums[mid]:
        if nums[left] <= target < nums[mid]:
            right = mid - 1
        else:
            left = mid + 1
    else:
        if nums[mid] < target <= nums[right]:
            left = mid + 1
        else:
            right = mid - 1

return False


# LeetCode 153 - Find Minimum in Rotated Sorted Array

left = 0
right = len(nums) - 1

while left < right:
    mid = (left + right) // 2

    if nums[mid] > nums[right]:
        left = mid + 1
    else:
        right = mid

return nums[left]


# LeetCode 162 - Find Peak Element

left = 0
right = len(nums) - 1

while left < right:
    mid = (left + right) // 2

    if nums[mid] < nums[mid + 1]:
        left = mid + 1
    else:
        right = mid

return left


# LeetCode 540 - Single Element in a Sorted Array

left = 0
right = len(nums) - 1

while left < right:
    mid = (left + right) // 2

    if mid % 2 == 1:
        mid -= 1

    if nums[mid] == nums[mid + 1]:
        left = mid + 2
    else:
        right = mid

return nums[left]


# LeetCode 4 - Median of Two Sorted Arrays

if len(nums1) > len(nums2):
    nums1, nums2 = nums2, nums1

m = len(nums1)
n = len(nums2)

left_size = (m + n + 1) // 2

left = 0
right = m

while left <= right:
    cut1 = (left + right) // 2
    cut2 = left_size - cut1

    L1 = nums1[cut1 - 1] if cut1 > 0 else float('-inf')
    R1 = nums1[cut1] if cut1 < m else float('inf')

    L2 = nums2[cut2 - 1] if cut2 > 0 else float('-inf')
    R2 = nums2[cut2] if cut2 < n else float('inf')

    if L1 <= R2 and L2 <= R1:
        if (m + n) % 2 == 1:
            return float(max(L1, L2))

        return (max(L1, L2) + min(R1, R2)) / 2

    elif L1 > R2:
        right = cut1 - 1

    else:
        left = cut1 + 1
raise ValueError("Invalid input arrays")


# LeetCode 74 - Search a 2D Matrix

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        left = 0
        right = (n * m) - 1

        while left <= right:
            mid = (left + right) // 2

            row = mid // n
            col = mid % n

            value = matrix[row][col]

            if value == target:
                return True
            elif value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False


# LeetCode 240 - Search a 2D Matrix II

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        row = 0
        col = n - 1

        while row < m and col >= 0:
            value = matrix[row][col]

            if value == target:
                return True
            elif value > target:
                col -= 1
            else:
                row += 1

        return False

    
# LeetCode 1901 - Find a Peak Element II

class Solution:
    def findPeakGrid(self, mat: list[list[int]]) -> listm = len(mat)
        n = len(mat[0])

        left = 0
        right = n - 1

        while left <= right:
            mid = (left + right) // 2

            maxRow = 0
            for i in range(m):
                if mat[i][mid] > mat[maxRow]maxRow = i

            current = mat[maxRow][mid]

            leftValue = mat[maxRow][mid - 1] if mid > 0 else -1
            rightValue = mat[maxRow][mid + 1] if mid < n - 1 else -1

            if current > leftValue and current > rightValue:
                return [maxRow, mid]
            elif leftValue > current:
                right = mid - 1
            else:
                left = mid + 1

        return [-1, -1]


# LeetCode 1021 - Remove Outermost Parentheses

class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        result = []
        depth = 0

        for ch in s:
            if ch == '(':
                if depth > 0:
                    result.append(ch)
                depth += 1
            else:
                depth -= 1
                if depth > 0:
                    result.append(ch)

        return ''.join(result)


# LeetCode 151 - Reverse Words in a String

class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        words.reverse()
        result = " ".join(words)
        return result


# LeetCode 1903 - Largest Odd Number in String

class Solution:
    def largestOddNumber(self, num: str) -> str:
        for i in range(len(num) - 1, -1, -1):
            if int(num[i]) % 2 != 0:
                return num[:i + 1]

        return ""


# LeetCode 205 - Isomorphic Strings

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        mapST = {}
        mapTS = {}

        for a, b in zip(s, t):
            if a in mapST and mapST[a] != b:
                return False

            if b in mapTS and mapTS[b] != a:
                return False

            mapST[a] = b
            mapTS[b] = a

        return True


# LeetCode 371 - Sum of Two Integers

class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF

        while b != 0:
            carry = ((a & b) << 1) & MASK
            a = (a ^ b) & MASK
            b = carry

        if a <= MAX_INT:
            return a

        return ~(a ^ MASK)


# LeetCode 796 - Rotate String

class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        return len(s) == len(goal) and goal in (s + s)


# LeetCode 451 - Sort Characters By Frequency

class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        ordered = sorted(freq.items(), key=lambda item: item[1], reverse=True)

        result = []
        for ch, count in ordered:
            result.append(ch * count)

        return "".join(result)


# LeetCode 1614 - Maximum Nesting Depth of the Parentheses

class Solution:
    def maxDepth(self, s: str) -> int:
        count = 0
        maxDepth = 0

        for ch in s:
            if ch == "(":
                count += 1
            elif ch == ")":
                count -= 1
            else:
                continue

            if maxDepth <= count:
                maxDepth = count

        return maxDepth


# LeetCode 13 - Roman to Integer

class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        total = 0

        for i in range(len(s)):
            value = values[s[i]]

            if i < len(s) - 1 and value < values[s[i + 1]]:
                total -= value
            else:
                total += value

        return total


