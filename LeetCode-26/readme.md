# LeetCode 26 — Remove Duplicates from Sorted Array

**Difficulty:** Easy  
**Topics:** Array, Two Pointers  
**Problem:** https://leetcode.com/problems/remove-duplicates-from-sorted-array/

## Problem Description

Given a sorted integer array `nums`, remove duplicate elements in-place so that each unique element appears only once.

Return `k`, the number of unique elements.

The first `k` positions of the original array must contain the unique elements in their original order. The remaining positions do not matter.

### Example 1

**Input:**
```python
nums = [1, 1, 2]
```

**Output:**
```python
k = 2
nums[:k] = [1, 2]
```

### Example 2

**Input:**
```python
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
```

**Output:**
```python
k = 5
nums[:k] = [0, 1, 2, 3, 4]
```

## My Problem-Solving Journey

### Attempt 1 — Comparing Adjacent Elements and Swapping

My initial idea was to traverse the sorted array, identify where adjacent elements differ, and move unique values toward the beginning.

```python
nums = [0,0,1,1,1,2,2,3,3,4]
k = 0

for i in range(0, len(nums)):
    if nums[i] != nums[i + 1]:
        nums[k], nums[i] = nums[i], nums[k]
        k += 1

print(k)
```

**Problems with this attempt:**

1. When `i` reaches the final index, `nums[i + 1]` is outside the array, causing an `IndexError`.
2. Swapping values changes elements that may be involved in later comparisons.
3. The final unique element needs to be handled correctly.

This helped me understand the importance of array boundaries and the difference between swapping and copying.

### Attempt 2 — Using a Read and Write Position

With guidance, I changed the approach to use two positions:

- `i` traverses the input array.
- `k` tracks the next position where a unique element should be stored.

I initially tried comparing `nums[i]` with `nums[i - 1]` and copying unique values into `nums[k]`.

Because the array is sorted and the copying approach does not overwrite unread elements, this comparison can work.

I later used `nums[k - 1]` to compare against the last unique element already stored.

## Final Accepted Solution

```python
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 1

        for i in range(1, len(nums)):
            if nums[k - 1] != nums[i]:
                nums[k] = nums[i]
                k += 1

        return k
```

## Explanation

1. Initialize `k = 1` because the first element is already unique. The problem guarantees a nonempty array.
2. Start traversing from index `1`.
3. Compare the current value `nums[i]` with the last stored unique value `nums[k - 1]`.
4. If they differ, copy the current value to `nums[k]`.
5. Increment `k` to indicate that another unique element has been stored.
6. Return `k` after processing the entire array.

The array is modified in-place without creating another list.

## Dry Run

**Input:**

```python
nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
```

Initially, `k = 1`.

| i | Current value | Last unique value | Action | k |
|---|---|---|---|---|
| 1 | 0 | 0 | Duplicate — skip | 1 |
| 2 | 1 | 0 | Copy 1 to index 1 | 2 |
| 3 | 1 | 1 | Duplicate — skip | 2 |
| 4 | 1 | 1 | Duplicate — skip | 2 |
| 5 | 2 | 1 | Copy 2 to index 2 | 3 |
| 6 | 2 | 2 | Duplicate — skip | 3 |
| 7 | 3 | 2 | Copy 3 to index 3 | 4 |
| 8 | 3 | 3 | Duplicate — skip | 4 |
| 9 | 4 | 3 | Copy 4 to index 4 | 5 |

**Final result:**

```python
k = 5
nums[:k] = [0, 1, 2, 3, 4]
```

## Complexity Analysis

**Time Complexity: O(n)**

The algorithm traverses the array once. Each iteration performs constant-time comparisons and assignments.

**Auxiliary Space Complexity: O(1)**

Only two integer variables, `i` and `k`, are used. No additional array or data structure is created.

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases | 362 / 362 |
| Runtime | 1 ms |
| Runtime Beats | 74.37% |
| Memory | 20.06 MB |
| Memory Beats | 99.19% |
| Time Complexity | O(n) |
| Auxiliary Space | O(1) |

*Runtime and memory percentiles are LeetCode submission measurements, not asymptotic complexity.*

## What I Learned

- How to modify a sorted array in-place.
- How to use separate read and write positions.
- Why copying can be more appropriate than swapping.
- How to avoid out-of-range indexing.
- How sorted input simplifies duplicate detection.
- How to analyze an algorithm's time and space complexity.

## Learning Reflection

I independently proposed the initial approach using adjacent comparisons and two positions.

However, I needed guidance to correct the indexing, replace swapping with copying, and refine the comparison condition.

I understand the final algorithm, but this was a **guided solution**, not a completely independent solution.

My next goal is to apply the concepts I've learned to unfamiliar problems without algorithmic hints.