# LeetCode 27 — Remove Element

**Difficulty:** Easy  
**Topics:** Array, Two Pointers  
**Problem Link:** https://leetcode.com/problems/remove-element/

## Problem Description

Given an integer array `nums` and an integer `val`, remove all occurrences of `val` in-place.

Return `k`, the number of elements that are not equal to `val`. The first `k` elements must contain the remaining values. Their order may change, and the elements after position `k - 1` do not matter.

### Examples

**Example 1**
```python
nums = [3, 2, 2, 3]
val = 3
# k = 2, nums[:k] = [2, 2]
```

**Example 2**
```python
nums = [0, 1, 2, 2, 3, 0, 4, 2]
val = 2
# k = 5, nums[:k] = [0, 1, 3, 0, 4]
```

## My Problem-Solving Approach

I initially planned to initialize `k = 0`, traverse the array, and use swapping to move the elements that should remain toward the beginning.

To understand how to implement this idea, I referred to a previously solved problem involving two pointers. After reviewing that approach, I adapted the logic to this problem and wrote the implementation.

This was a **reference-assisted solution**, rather than a completely independent discovery.

## My Accepted Python Solution

```python
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k], nums[i] = nums[i], nums[k]
                k += 1
        return k
```

## Algorithm Explanation

1. Initialize `k = 0` to represent the number of valid elements found.
2. Traverse the array using `i`.
3. If `nums[i] != val`, swap `nums[i]` with `nums[k]`.
4. Increment `k` to mark the next available position.
5. If `nums[i] == val`, skip the element.
6. Return `k` after traversing the array.

The first `k` elements now contain all values other than `val`.

## Dry Run

**Input:**

```python
nums = [3, 3, 2, 2]
val = 3
```

| i | Current value | Action | Array | k |
|---|---|---|---|---|
| 0 | 3 | Skip | [3, 3, 2, 2] | 0 |
| 1 | 3 | Skip | [3, 3, 2, 2] | 0 |
| 2 | 2 | Swap indices 0 and 2 | [2, 3, 3, 2] | 1 |
| 3 | 2 | Swap indices 1 and 3 | [2, 2, 3, 3] | 2 |

**Final result:**

```python
k = 2
nums[:k] = [2, 2]
```

## Complexity Analysis

**Time Complexity: O(n)**

The algorithm traverses the array once. Each comparison and swap takes constant time.

**Auxiliary Space Complexity: O(1)**

Only a constant number of variables are used. No additional array is created.

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases | 116 / 116 |
| Runtime | 1 ms |
| Runtime Beats | 7.34% |
| Memory | 19.13 MB |
| Memory Beats | 67.15% |
| Time Complexity | O(n) |
| Auxiliary Space | O(1) |

*Runtime and memory percentiles are submission measurements, not asymptotic complexity.*

## What I Learned

- How to adapt a previously learned two-pointer approach to another problem.
- How to move valid elements toward the beginning of an array.
- How to modify an array in-place without reducing its physical length.
- How to use a read pointer and a write pointer.
- How to analyze an algorithm's time and space complexity.

## Personal Reflection

I initially formed an idea involving `k`, traversal, and swapping. However, I consulted a previously solved problem to understand the implementation and then adapted that technique to this problem.

I successfully implemented the algorithm and passed all 116 test cases.

**Solution classification: Reference-assisted.**

My next goal is to solve an unfamiliar problem without consulting previous solutions or receiving algorithmic hints.