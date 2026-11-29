# 283. Move Zeroes

**Difficulty:** Easy  
**Topics:** Array, Two Pointers  
**Language:** Python  
**Status:** Accepted  
**Problem Link:** https://leetcode.com/problems/move-zeroes/

---

## Problem Description

Given an integer array `nums`, move all zeroes to the end while maintaining the relative order of the nonzero elements.

The array must be modified **in-place**, without creating a copy.

### Example 1

**Input:**
```python
nums = [0, 1, 0, 3, 12]
```

**Expected Array:**
```python
[1, 3, 12, 0, 0]
```

### Example 2

**Input:**
```python
nums = [0]
```

**Expected Array:**
```python
[0]
```

---

## Approach 1 — My Initial Idea (Remove and Append)

My first idea was straightforward:

1. Traverse the array.
2. Whenever a zero is encountered, remove it.
3. Append a zero to the end.
4. Continue until the traversal is complete.

I wanted to modify the original list without creating another list.

### My Initial Implementation

```python
nums = [0, 0, 1, 0, 3]

for i in range(len(nums)):
    if nums[i] == 0:
        nums.remove(nums[i])
        nums.append(0)

print(nums)
```

### What I Learned

Although this approach can produce the correct output for many inputs, modifying the list while traversing it by index is difficult to reason about because removal shifts elements.

The implementation is not correct for every valid input.

For example:

```python
nums = [0, 0, 1]
```

The loop can move a zero back into an already processed position, leaving the result incorrect.

### Complexity Analysis

**Time Complexity: O(n²)**

The loop executes O(n) times, while `remove()` can take O(n) time because it searches for an element and shifts the remaining elements.

**Auxiliary Space Complexity: O(1)**

The algorithm modifies the original list without allocating another array.

---

## Alternative Version of My Initial Idea

After solving the problem, I encountered another implementation that uses the same remove-and-append concept.

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        number_of_zeros = nums.count(0)

        while number_of_zeros > 0:
            nums.remove(0)
            nums.append(0)
            number_of_zeros -= 1
```

### How It Works

1. Count the total number of zeroes.
2. Remove the first zero.
3. Append a zero at the end.
4. Repeat exactly as many times as the original number of zeroes.

Unlike my initial indexed-loop implementation, this version does not rely on shifting indices to determine how many zeroes remain.

### Complexity

- **Time Complexity:** O(n²) worst case
- **Auxiliary Space Complexity:** O(1)

The solution I examined was reported as achieving a **100% memory ranking** on LeetCode, with 19.5 MB displayed.

This is a useful reminder that a strong memory ranking does not necessarily mean the fastest algorithm.

*This alternative was a solution I examined after completing my own implementation, not my accepted submission.*

---

## Approach 2 — Optimized Two-Pointer Solution

After exploring my initial approach, I learned a more efficient technique using two pointers.

The goal was to move all nonzero elements toward the beginning of the array without using `remove()` or `append()`.

### Understanding the Two Pointers

Two variables are used:

- `i` — scans every element of the array.
- `position` — tracks the index where the next nonzero element should be placed.

The important observation is that `position` only moves forward when a nonzero element is found.

### Algorithm

1. Initialize `position = 0`.
2. Traverse the array using `i`.
3. If `nums[i]` is not zero:
   - Swap `nums[i]` with `nums[position]`.
   - Increase `position` by one.
4. Otherwise, skip the zero.
5. Continue until the entire array is processed.

The relative order of nonzero elements is preserved because they are processed from left to right.

---

## My Accepted Python Solution

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        position = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[position], nums[i] = nums[i], nums[position]
                position += 1
```

---

## Step-by-Step Dry Run

**Input:**

```python
nums = [0, 0, 1, 0, 3]
```

Initially:

```python
position = 0
```

| Index `i` | Current Element | Operation | Array After Operation | `position` |
|---|---|---|---|---|
| 0 | 0 | Skip | `[0, 0, 1, 0, 3]` | 0 |
| 1 | 0 | Skip | `[0, 0, 1, 0, 3]` | 0 |
| 2 | 1 | Swap indices 0 and 2 | `[1, 0, 0, 0, 3]` | 1 |
| 3 | 0 | Skip | `[1, 0, 0, 0, 3]` | 1 |
| 4 | 3 | Swap indices 1 and 4 | `[1, 3, 0, 0, 0]` | 2 |

**Final Array:**

```python
[1, 3, 0, 0, 0]
```

---

## Complexity Analysis

### Time Complexity — O(n)

The array is traversed exactly once.

Each iteration performs a comparison and, when required, a constant-time swap.

Therefore:

**Time Complexity: O(n)**

### Auxiliary Space Complexity — O(1)

The solution uses only two variables:

```python
position
i
```

No additional list or data structure is created.

Therefore:

**Auxiliary Space Complexity: O(1)**

---

## Mistakes and Debugging

### Mistake 1 — Incorrect Loop Boundary

Initially, I used:

```python
range(len(nums) - 1)
```

This skipped the final element.

I corrected it to:

```python
range(len(nums))
```

### Mistake 2 — Updating Position for Zeroes

In my first attempt at the optimized approach, I increased `position` when the current element was zero.

However, `position` represents the next available location for a nonzero element.

I learned that it must increase only after a nonzero element has been placed.

### Mistake 3 — Understanding the Swap

I initially thought each zero needed to be moved directly to the last index.

Through a step-by-step walkthrough, I learned that placing nonzero elements at the front naturally moves the zeroes toward the end.

### Mistake 4 — Understanding Pointer Movement

At first, I confused the responsibilities of `i` and `position`.

I learned that:

- `i` moves on every iteration.
- `position` moves only when a nonzero element is processed.

This distinction helped me correct my implementation.

---

## Performance Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Initial indexed remove-and-append | O(n²) | O(1) |
| Count zeroes, then remove-and-append | O(n²) | O(1) |
| Two pointers with swapping | **O(n)** | **O(1)** |

The two-pointer approach provides a better worst-case time complexity while maintaining constant auxiliary space.

---

## My Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 75 / 75 |
| Runtime | 5 ms |
| Runtime Beats | 51.42% |
| Memory | 20.18 MB |
| Memory Beats | 94.30% |
| Submission Date | November 29, 2026 |

---

## What I Learned

- How to modify arrays in-place.
- Why removing elements from a list can be inefficient.
- How list removal affects indexing during traversal.
- How to use two pointers for array manipulation.
- How to preserve the order of nonzero elements.
- How to swap elements using Python multiple assignment.
- How to mentally dry-run array transformations.
- How to compare algorithmic complexity with LeetCode benchmark results.
- Why O(1) auxiliary space does not automatically imply an optimal time complexity.

---

## Key Takeaway

This problem helped me understand how a straightforward array manipulation idea can be improved using a more efficient technique.

I independently developed the initial remove-and-append idea. After guided exploration, I learned the two-pointer technique, corrected my implementation, and successfully submitted an O(n) solution.

I also examined another implementation based on my original idea and learned that two solutions can use the same auxiliary space while having different time complexities.

**Final Complexity: O(n) Time | O(1) Auxiliary Space**