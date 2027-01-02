Problem: Valid Palindrome
Pattern: Two Pointers
Time Complexity: O(n)
Space Complexity: O(1)
Idea:
Compare beginning and end.
Move towards the center.
If any mismatch → False.
If all match → True.


Problem:Longest Common Prefix
Pattern: Character-by-character comparison
Idea:
1. Find shortest string length.
2. Compare characters at the same index.
3. If all strings match, add character.
4. Stop on first mismatch.
Time Complexity: O(n × m)
n = number of strings
m = length of shortest string
Space Complexity: O(1) (excluding output string)


Problem:Longest Substring Without Repeating Characters
Pattern:Sliding Window + HashSet
Idea:
Expand window with right pointer.
If duplicate appears,
shrink window using left pointer.
Track maximum length.
Time Complexity:O(n)
Space Complexity:O(n)


Problem:Valid Parentheses
Pattern:Stack + Dictionary
Idea:Push opening brackets into stack.
When a closing bracket appears:
    Check if stack is empty.
    Check if top of stack matches.
    If not, return False.
    Otherwise pop.
At the end:
Stack must be empty.
Time Complexity:O(n)
Space Complexity:O(n)


🔗🔗Very Important: Constraint Analysis
You asked how experts identify algorithms from constraints.
Here's the cheat sheet I want you to remember.
1. Analyze the constraints on the input size (N).
N ≤ 10 Plain Text
Anything works
Even: Plain Text
O(n³)
2. N ≤ 100 Plain Text
O(n²) ✅
O(n³) sometimes ✅
3. N ≤ 1,000 Plain Text
O(n²) ✅
O(n³) ❌
4. N ≤ 100,000 Plain Text
O(n) ✅
O(n log n) ✅
O(n²) ❌
5. N ≤ 1,000,000 Plain Text
O(n) ✅
O(n log n) maybe ✅
O(n²) impossible ❌


Problem:merge Sorted Array
Pattern:Two Pointers (Backward Merge)
Idea:
Use three pointers:
p1 = last valid element in nums1
p2 = last element in nums2
write = last position in nums1
Compare nums1[p1] and nums2[p2].
Place the larger value at write.
Move the corresponding pointer.
Move write.
If nums2 still has remaining elements,
copy them into nums1.
Time Complexity: O(m + n)
Space Complexity: O(1)


Problem: Remove Duplicates from Sorted Array
Pattern:Two Pointers
Idea: Use a read pointer to scan the array.
Use a write pointer to place unique elements.
If current element is different from the last unique element:
    copy it to write position
    move write
Return write as the count of unique elements.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Remove Duplicates from Sorted Array II
Pattern: Two Pointers
Idea:
Allow at most 2 occurrences.
Keep first two elements.
For each new element:
    Compare with nums[write-2]
    If different:
        keep it
        move write
    If same:
        skip it
Return write.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Majority Element
Pattern: Boyer-Moore Voting Algorithm
Idea:
Maintain a candidate and a count.
If count becomes 0:
    Choose current element as candidate.
If current element equals candidate:
    Increase count.
Otherwise:
    Decrease count.
At the end:
    Candidate is the majority element.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Rotate Array
Pattern: Reverse + Two Pointers
Idea:
Move last k elements to the front.
Reverse whole array.
Reverse first k elements.
Reverse remaining elements.
Use a helper reverse function with two pointers.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Remove Element
Pattern: Two Pointers
Idea:
Use a read pointer to scan all elements.
Use a write pointer to store only valid elements.
If nums[read] != val:
    copy nums[read] to nums[write]
    move write.
Return write as the count of remaining elements.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Move Zeroes
Pattern: Two Pointers
Idea:
Use a read pointer to scan all elements.
Use a write pointer to place non-zero elements at the front.
After placing all non-zero elements,
fill the remaining positions with zeros.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Container With Most Water
Pattern: Two Pointers
Idea:
Use two pointers at the ends of the array.
Calculate the area using:
min(left_height, right_height) * width.
Update the maximum area.
Move the pointer with the smaller height.
Repeat until both pointers meet.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: 3Sum
Pattern: Sorting + Two Pointers
Idea:
Sort the array.
Fix one element using a loop.
Use left and right pointers to find the remaining two numbers.
If total < 0:
    move left.
If total > 0:
    move right.
If total == 0:
    store triplet.
    move both pointers.
    skip duplicate values.
Skip duplicate fixed elements.
Time Complexity: O(n²)
Space Complexity: O(1)


Problem: Trapping Rain Water
Pattern: Two Pointers
Idea:
Use two pointers from both ends.
Maintain left_max and right_max.
If height[left] < height[right]:
    process left side.
    if height[left] >= left_max:
        update left_max.
    else:
        add left_max - height[left] to water.
    move left.
Else:
    process right side.
    if height[right] >= right_max:
        update right_max.
    else:
        add right_max - height[right] to water.
    move right.
Return total trapped water.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Best Time to Buy and Sell Stock
Pattern: Running Minimum / Greedy
Idea:
Maintain the minimum price seen so far.
For each price:
    calculate current profit using:
    current_price - min_price.
Update the maximum profit if the current profit is larger.
Update the minimum price whenever a smaller price is found.
Return the maximum profit.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Merge Intervals
Pattern: Sorting + Intervals
Idea:
Sort the intervals by start time.
Add the first interval to the result.
For each remaining interval:
    Compare it with the last interval in result.
    If current_start <= last_end:
        Merge intervals by updating the end value.
    Else:
        Append the current interval.
Return the merged intervals.
Time Complexity: O(n log n)
Space Complexity: O(n)


Problem: Insert Interval
Pattern: Intervals + Merge Intervals
Idea:
Traverse all intervals once.
If the current interval comes completely before the new interval:
    append the current interval.
If the current interval comes completely after the new interval:
    append the new interval.
    make the current interval the new interval.
If intervals overlap:
    merge them by updating the start and end of newInterval.
After traversal, append the final newInterval.
Time Complexity: O(n)
Space Complexity: O(n)


Problem: Non-overlapping Intervals
Pattern: Greedy + Intervals
Idea:
Sort intervals by start time.
Track the end of the previously kept interval.
If the current interval overlaps:
    increase removed count.
    keep the interval with the smaller end value.
Else:
    update the previous end.
Return the number of intervals removed.
Time Complexity: O(n log n)
Space Complexity: O(1)


Problem: Minimum Number of Arrows to Burst Balloons
Pattern: Greedy + Intervals
Idea:
Sort balloons by their ending position.
Place the first arrow at the end of the first balloon.
For each next balloon:
    If its start is greater than the current arrow position:
        Need a new arrow.
        Place the arrow at the end of the current balloon.
    Otherwise:
        The current arrow bursts it.
Return the total number of arrows.
Time Complexity: O(n log n)
Space Complexity: O(1)


Problem: Partition Labels
Pattern: Greedy + HashMap
Idea:
Store the last occurrence index of every character.
Traverse the string while maintaining the current partition end.
Update partition_end using the farthest last occurrence seen so far.
When the current index reaches partition_end:
    close the partition.
    calculate its length.
    start a new partition.
Return all partition lengths.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Jump Game
Pattern: Greedy
Idea:
Maintain the farthest reachable index.
For each index:
    If the current index is greater than the farthest reachable index:
        return False.
    Update the farthest reachable index using:
        max(max_reach, i + nums[i]).
If the traversal completes:
    return True.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Jump Game II
Pattern: Greedy
Idea:
Maintain the current jump range and the farthest reachable index.
For each index:
    Update the farthest reachable position.
    When the current index reaches the end of the current jump range:
        Increase jump count.
        Extend the jump range to the farthest reachable position.
Return the minimum number of jumps needed to reach the last index.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Gas Station
Pattern: Greedy
Idea:
Track total gas-cost difference to check if a solution exists.
Maintain a current tank and a candidate starting station.
If tank becomes negative:
    Current start cannot work.
    Set start = current index + 1.
    Reset tank to 0.
After traversal:
    If total gas-cost difference is negative:
        return -1.
    Otherwise:
        return start.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Candy
Pattern: Greedy
Idea:
Give every child 1 candy initially.
Left → Right:
If a child has a higher rating than the left neighbour,
give one more candy than the left neighbour.
Right → Left:
If a child has a higher rating than the right neighbour,
ensure it has more candies than the right neighbour.
Use max() so we do not destroy the work done by the first pass.
Sum all candies and return the total.
Time Complexity: O(n)
Space Complexity: O(n)


Problem: Hand of Straights
Pattern: Greedy + HashMap (Counter)
Idea:
Sort the hand.
Store the frequency of each card.
Always start from the smallest available card.
If a card is still available:
    Try to create a consecutive group of size groupSize.
For each required card:
    If it is missing or its frequency is 0:
        return False.
    Otherwise decrease its frequency.
If all groups are successfully formed:
    return True.
Time Complexity: O(n log n)
Space Complexity: O(n)


Problem: Merge Triplets to Form Target Triplet
Pattern: Greedy
Idea:
Ignore any triplet that exceeds the target in any position.
A valid triplet can contribute values toward the target.
Track which target positions (0, 1, 2) have been achieved.
If all three target positions are found among valid triplets:
    return True
Otherwise:
    return False
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Valid Parenthesis String
Pattern: Greedy (Min/Max Open Count)
Idea:
Maintain min_open and max_open.
For each character:
    If '(':
        increase both counts.
    If ')':
        decrease both counts.
    If '*':
        decrease min_open and increase max_open.
    If max_open < 0:
        return False.
    Keep min_open at least 0.
At the end:
    Return True if min_open == 0.
Time Complexity: O(n)
Space Complexity: O(1)


Problem: Boats to Save People
Pattern: Greedy + Two Pointers
Idea:
Sort people by weight.
Use left and right pointers for the lightest and heaviest people.
While left <= right:
    If their combined weight <= limit:
        Move left forward.
    Move right backward.
    Increase boat count.
Return the minimum number of boats.
Time Complexity: O(n log n)
Space Complexity: O(n) worst-case for Python sorting.


Problem: Binary Search
Pattern: Binary Search
Idea:
Use left and right pointers on a sorted array.
While left <= right:
    Calculate mid = (left + right) // 2.
    If nums[mid] == target:
        return mid.
    If target < numsMove right to mid - 1.
    Otherwise:
        Move left to mid + 1.
If target is not found:
    return -1.
Time Complexity: O(log n)
Space Complexity: O(1)

Problem: Search Insert Position
Pattern: Binary Search
Idea:
Use left and right pointers on a sorted array.
While left <= right:
    Calculate mid = (left + right) // 2.
    If nums[mid] == target:
        return mid.
    If target < numsMove right to mid - 1.
    Otherwise:
        Move left to mid + 1.
If target is not found:
    Return left as the insertion position.
Time Complexity: O(log n)
Space Complexity: O(1)


Problem: Find First and Last Position of Element in Sorted Array
Pattern: Binary Search
Idea:
Perform two binary searches on the sorted array.
First occurrence:
    When target is found, save mid.
    Continue searching left using right = mid - 1.
Last occurrence:
    When target is found, save mid.
    Continue searching right using left = mid + 1.
If target is absent, return [-1, -1].
Otherwise, return [first, last].
Time Complexity: O(log n)
Space Complexity: O(1)


Problem: Search in Rotated Sorted Array
Pattern: Modified Binary Search
Idea:
Use left and right pointers.
Calculate mid and check if nums[mid] equals target.
Identify which half is sorted.
If the left half is sorted:
    Check whether target lies within that half.
    Move right or left accordingly.
Otherwise:
    Check whether target lies within the sorted right half.
    Move left or right accordingly.
If target is found:
    Return its index.
Otherwise:
    Return -1.
Time Complexity: O(log n)
Space Complexity: O(1)


Problem: Search in Rotated Sorted Array II
Pattern: Modified Binary Search
Idea:
Use binary search on a rotated array with duplicates.
If nums[mid] equals target:
    return True.
If left, mid and right values are equal:
    shrink both boundaries.
Otherwise:
    identify the sorted half.
    search the half that may contain the target.
Return False if target is not found.
Time Complexity: O(n) worst case
Space Complexity: O(1)


Problem: Find Minimum in Rotated Sorted Array
Pattern: Modified Binary Search
Idea:
Use left and right pointers.
While left < right:
    Calculate mid = (left + right) // 2.
    If nums[mid] > nums[right]:
        Move left to mid + 1.
    Else:
        Move right to mid.
When both pointers meet:
    Return nums[left].
Time Complexity: O(log n)
Space Complexity: O(1)


Problem: Find Peak Element
Pattern: Binary Search
Idea:
Use left and right pointers.
While left < right:
    Calculate mid = (left + right) // 2.
    If nums[mid] < nums[mid + 1]:
        Move left to mid + 1.
    Else:
        Move right to mid.
When both pointers meet:
    Return left as the peak index.
Time Complexity: O(log n)
Space Complexity: O(1)


Problem: Single Element in a Sorted Array
Pattern: Modified Binary Search
Idea:
Use left and right pointers.
While left < right:
    Calculate mid and adjust it to an even index.
    If nums[mid] == nums[mid + 1]:
        The pair is valid.
        Move left to mid + 2.
    Else:
        The single element is at mid or to its left.
        Move right to mid.
Return nums[left].
Time Complexity: O(log n)
Space Complexity: O(1)


Problem: Median of Two Sorted Arrays
Pattern: Binary Search on Partition
Idea:
Perform binary search on the shorter array.
Divide both arrays into left and right partitions.
Use cut1 and cut2 to control the number of elements on the left.
Find the four boundary values L1, R1, L2 and R2.
Use negative or positive infinity for missing boundaries.
If L1 <= R2 and L2 <= R1:
    The partition is valid.
    If total length is odd:
        Return max(L1, L2).
    Otherwise:
        Return (max(L1, L2) + min(R1, R2)) / 2.
If L1 > R2:
    Move the first partition left.
Otherwise:
    Move the first partition right.
Time Complexity: O(log(min(m, n) + 1))
Space Complexity: O(1)


Problem: 74. Search a 2D Matrix

Pattern: Binary Search (Virtual 1D Indexing)

Idea:
Treat the sorted 2D matrix as a virtual 1D sorted array without flattening it.

1. Find the number of rows (m) and columns (n).
2. Initialise left = 0 and right = m*n - 1.
3. Calculate mid using binary search.
4. Convert mid into matrix coordinates:
   row = mid // n
   col = mid % n
5. Compare matrix[row][col] with target.
6. Return True if found.
7. Otherwise, adjust the search boundaries.
8. Return False if the target is absent.

Time Complexity: O(log(m*n))

Space Complexity: O(1)


Problem: 240. Search a 2D Matrix II

Pattern: Staircase Search (Matrix Elimination)

Idea:
Start from the top-right corner of the matrix.

1. Calculate the number of rows (m) and columns (n).
2. Initialise row = 0 and col = n - 1.
3. Compare matrix[row][col] with target.
4. If equal, return True.
5. If greater, move left by decreasing col.
6. If smaller, move down by increasing row.
7. Continue while row < m and col >= 0.
8. Return False if the target is not found.

Time Complexity: O(m + n)

Space Complexity: O(1)


Problem: 1901. Find a Peak Element II

Pattern: Binary Search on Columns

Idea:
1. Select the middle column.
2. Find the row containing its maximum element.
3. Compare that element with its left and right neighbours.
4. If greater than both, return [row, col].
5. If the left neighbour is greater, search the left half.
6. Otherwise, search the right half.
7. Repeat until a peak is found.

Time Complexity: O(m log n)

Space Complexity: O(1)


Problem: 1021. Remove Outermost Parentheses

Pattern: String Traversal (Depth Counter)

Idea:
1. Initialise an empty result list and depth = 0.
2. Traverse each character.
3. For '(', append only if depth > 0, then increase depth.
4. For ')', decrease depth first, then append if depth > 0.
5. This skips the outermost pair of each primitive group.
6. Join the result list into a string.

Time Complexity: O(n)

Space Complexity: O(n)


Problem: 151. Reverse Words in a String

Pattern: String Manipulation

Idea:
1. Use split() to separate words and remove extra spaces.
2. Reverse the order of words using reverse().
3. Join the words with a single space using " ".join().
4. Return the resulting string.

Time Complexity: O(n)

Space Complexity: O(n)


Problem: 1903. Largest Odd Number in String

Pattern: Greedy (Right-to-Left Traversal)

Idea:
1. Traverse the string from right to left.
2. Convert each digit character to an integer.
3. Check whether the digit is odd using % 2 != 0.
4. When the first odd digit is found, return the substring from index 0 through that digit.
5. If no odd digit exists, return an empty string.

Time Complexity: O(n)

Space Complexity: O(1) auxiliary, excluding the returned substring.


Problem: 205. Isomorphic Strings

Pattern: Hash Map (Bidirectional Mapping)

Idea:
1. Create two dictionaries: mapST and mapTS.
2. Traverse both strings simultaneously using zip().
3. Check whether an existing mapping conflicts.
4. Return False if either direction has a conflict.
5. Otherwise, store both mappings.
6. Return True if all character pairs are valid.

Time Complexity: O(n)

Space Complexity: O(1) for fixed ASCII character set.


Problem: 371. Sum of Two Integers
Pattern: Bit Manipulation
Idea:
1. Use XOR (^) to add bits without carrying.
2. Use AND (&) and left shift (<< 1) to calculate the carry.
3. Apply a 32-bit mask to handle negative integers in Python.
4. Repeat until the carry becomes zero.
5. Convert the result to a signed integer if necessary.

Time Complexity: O(1)
Space Complexity: O(1)


Problem: 796. Rotate String
Pattern: String Matching (Concatenation)
Idea:
1. Check whether s and goal have equal lengths.
2. If lengths differ, return False.
3. Concatenate s with itself.
4. Every possible rotation of s appears in s + s.
5. Return whether goal exists inside s + s.

Time Complexity: O(n²) worst case for basic substring matching.
Space Complexity: O(n)


Problem: 451. Sort Characters By Frequency
Pattern: Hash Map + Frequency Sorting
Idea:
1. Count character frequencies using a dictionary.
2. Sort character-frequency pairs by frequency in descending order.
3. Repeat each character according to its frequency.
4. Join the resulting strings and return the answer.

Time Complexity: O(n + k log k), simplifies to O(n) for a fixed character set.
Space Complexity: O(n + k), including output; O(n) for this problem.


Problem: 1614. Maximum Nesting Depth of the Parentheses

Pattern: String Traversal (Depth Counter)

Idea:
1. Initialise count = 0 and maxDepth = 0.
2. Traverse each character in the string.
3. Increase count when encountering '('.
4. Decrease count when encountering ')'.
5. Skip other characters.
6. Update maxDepth whenever count exceeds the previous maximum.
7. Return maxDepth.

Time Complexity: O(n)

Space Complexity: O(1)


Problem: 13. Roman to Integer

Pattern: Hash Map + Conditional Addition/Subtraction

Idea:
1. Store Roman numeral values in a dictionary.
2. Traverse the string from left to right.
3. Retrieve the current symbol's value.
4. If the current value is smaller than the next value, subtract it.
5. Otherwise, add it.
6. Return the total.

Time Complexity: O(n)

Space Complexity: O(1)


