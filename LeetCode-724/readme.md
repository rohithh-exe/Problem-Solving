# 724. Find Pivot Index

**Difficulty:** Easy  
**Language:** Python  
**Topic:** Array, Prefix Sum  
**Status:** Accepted  
**Date:** 23 December 2026

## Problem Description

Given an integer array `nums`, find the index where the sum of all elements on the left side is equal to the sum of all elements on the right side.

If multiple pivot indices exist, return the leftmost index. If no pivot index exists, return `-1`.

## Example

```python
Input: nums = [1, 7, 3, 6, 5, 6]
Output: 3
```

Explanation:

- Left sum = 1 + 7 + 3 = 11
- Right sum = 5 + 6 = 11

Since both sums are equal, the pivot index is `3`.

## My Approach

I used the running sum approach to solve this problem without creating any additional arrays.

First, I calculated the total sum of the array and initialized the left sum as zero.

During each iteration, I subtracted the current element from the total sum to get the right sum. Then, I compared both sums. If they were equal, I returned the current index. Otherwise, I added the current element to the left sum and continued the iteration.

## Initial Attempt

```python
nums = [1,7,3,6,5,6]
total = sum(nums)
left = 0

for i in range(len(nums)):
    total -= nums[i]
    left += nums[i]
    print(i if total == left else -1)
```

## Mistakes and Corrections

- Initially, I updated the left sum before comparing both sums. This included the current element in the left sum.
- I corrected the order of the statements with the help of hints.
- In another attempt, I placed the sum updates inside the equality condition, which prevented the sums from updating properly.
- I also encountered a problem when multiple pivot indices existed.
- I identified that using a return statement inside the equality condition would return the first pivot index and prevent further iterations.

## Final Solution

```python
class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        res = -1

        for i in range(len(nums)):
            total -= nums[i]

            if total == left:
                return i

            left += nums[i]

        return res
```

## Algorithm

1. Calculate the total sum of the array.
2. Initialize `left = 0` and `res = -1`.
3. Traverse the array.
4. Subtract the current element from the total sum.
5. Compare the left and right sums.
6. Return the current index if both sums are equal.
7. Otherwise, update the left sum.
8. Return `-1` if no pivot index is found.

## Dry Run

**Input:** `[1, 7, 3, 6, 5, 6]`

Initial total = 28, left = 0

| Index | Element | Left Sum | Right Sum | Equal |
|---|---|---|---|---|
| 0 | 1 | 0 | 27 | No |
| 1 | 7 | 1 | 20 | No |
| 2 | 3 | 8 | 17 | No |
| 3 | 6 | 11 | 11 | Yes |

**Output:** `3`

## Why This Approach Works

The current element is removed from the total sum before comparison and added to the left sum after comparison. Therefore, both sums exclude the current element.

Since the array is traversed from left to right, returning immediately when both sums are equal ensures that the leftmost pivot index is returned.

## Edge Cases

| Input | Expected Output |
|---|---|
| `[1, 2, 3]` | `-1` |
| `[2, 1, -1]` | `0` |
| `[0, 0, 0]` | `0` |
| `[5]` | `0` |
| `[-1, -1, 0, 1, 1, 0]` | `5` |

## Complexity Analysis

**Time Complexity: O(n)**

Calculating the total sum takes O(n), and traversing the array takes at most O(n).

**Space Complexity: O(1)**

Only a few variables are used without creating any additional arrays.

## Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases | 747/747 |
| Runtime | 3 ms |
| Runtime Beats | 98.35% |
| Memory | 20.37 MB |
| Memory Beats | 23.65% |

## What I Learned

- How to find a pivot index using running sums.
- The importance of the order of statements inside a loop.
- How to calculate left and right sums without additional arrays.
- How an early return helps handle multiple valid answers.
- How to identify logical errors using a dry run.

## Solving Experience

I developed the initial approach myself but required hints to correct the order of the sum updates. I independently identified the use of an early return to handle multiple pivot indices.

This problem helped me improve my understanding of running sums and loop execution.

## Problem Link

[LeetCode 724 — Find Pivot Index](https://leetcode.com/problems/find-pivot-index/)