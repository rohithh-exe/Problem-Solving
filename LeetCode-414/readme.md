# 414. Third Maximum Number

**Difficulty:** Easy  
**Topic:** Array, Sorting  
**Language:** Python  
**Status:** Accepted — 35/35 Test Cases Passed

**Problem Link:** https://leetcode.com/problems/third-maximum-number/

---

## Problem Description

Given an integer array `nums`, return the **third distinct maximum number** in the array.

If the third distinct maximum does not exist, return the maximum number instead.

**Important:** Duplicate numbers must only be counted once.

### Example 1

**Input:**
```python
nums = [3, 2, 1]
```

**Output:**
```python
1
```

**Explanation:** The distinct numbers in descending order are `[3, 2, 1]`. The third maximum is `1`.

### Example 2

**Input:**
```python
nums = [1, 2]
```

**Output:**
```python
2
```

**Explanation:** There are only two distinct numbers, so we return the maximum number.

### Example 3

**Input:**
```python
nums = [2, 2, 3, 1]
```

**Output:**
```python
1
```

**Explanation:** After removing duplicates and sorting, the array becomes `[3, 2, 1]`. The third distinct maximum is `1`.

---

## My Approach — Remove Duplicates and Sort

My initial idea was to remove duplicate elements from the array and then find the third element.

I searched Python documentation to learn how to remove duplicates and discovered `dict.fromkeys()`.

However, my first implementation did not consider that the problem required the **third largest distinct element**, not simply the third unique element in the original order.

After analyzing a failed test case, I corrected my approach by sorting the unique elements in descending order.

### Algorithm

1. Remove duplicate elements using `dict.fromkeys(nums)`.
2. Convert the resulting dictionary keys into a list.
3. Sort the unique numbers in descending order using `sorted(..., reverse=True)`.
4. Check whether at least three distinct elements exist.
5. If there are at least three, return the element at index `2`.
6. Otherwise, return the maximum element.

---

## My Accepted Python Solution

```python
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = sorted(list(dict.fromkeys(nums)), reverse=True)
        if len(nums) >= 3:
            return nums[2]
        else:
            return max(nums)
```

---

## Step-by-Step Dry Run

**Input:**
```python
nums = [1, 2, 2, 5, 3, 5]
```

### Step 1 — Remove Duplicates

```python
nums = list(dict.fromkeys(nums))
```

**Result:**
```python
[1, 2, 5, 3]
```

The duplicate occurrences of `2` and `5` are removed.

### Step 2 — Sort in Descending Order

```python
nums = sorted(nums, reverse=True)
```

**Result:**
```python
[5, 3, 2, 1]
```

### Step 3 — Check the Number of Distinct Elements

```python
if len(nums) >= 3:
```

Here:

```python
len(nums) = 4
```

Since `4 >= 3` is `True`, we can return the third distinct maximum.

### Step 4 — Return the Third Maximum

```python
return nums[2]
```

| Index | Value | Position |
|---|---|---|
| 0 | 5 | First maximum |
| 1 | 3 | Second maximum |
| 2 | 2 | Third maximum |
| 3 | 1 | Fourth maximum |

**Final Output:**
```python
2
```

---

## My Initial Mistake and Debugging Process

### Initial Implementation

```python
class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = list(dict.fromkeys(nums))
        if len(nums) >= 3:
            return nums[2]
        else:
            return max(nums)
```

### What Went Wrong?

I initially misunderstood the problem as asking for the third unique element instead of the third largest unique element.

My original code removed duplicates correctly, but it did not sort the array.

For example:

```python
nums = [1, 2, 2, 5, 3, 5]
```

After removing duplicates:

```python
[1, 2, 5, 3]
```

My original code returned:

```python
nums[2]  # 5
```

However, the correct answer is `2`.

### Failed Submission

| Metric | Result |
|---|---|
| Status | Wrong Answer |
| Test Cases Passed | 23/35 |
| My Output | 5 |
| Expected Output | 2 |

### How I Fixed It

I realized that removing duplicates does not automatically arrange the numbers in descending order.

I added sorting:

```python
nums = sorted(list(dict.fromkeys(nums)), reverse=True)
```

Now the array becomes:

```python
[5, 3, 2, 1]
```

So:

```python
nums[2]  # 2
```

After making this correction, my solution passed all 35 test cases.

---

## Complexity Analysis

Let `n` be the number of elements in the input array.

### Time Complexity — O(n log n)

1. Removing duplicates using `dict.fromkeys()` takes O(n) expected time.
2. Converting the dictionary keys into a list takes O(n) time.
3. Sorting the unique elements takes O(k log k) time, where `k` is the number of distinct elements and `k <= n`.
4. Checking the length and accessing an element take O(1) time.
5. `max(nums)` takes O(k) time when the fallback branch executes.

The sorting step dominates the overall complexity.

**Overall Time Complexity: O(n log n)**

### Space Complexity — O(n)

The algorithm creates additional data structures to store the unique elements and the sorted list.

In the worst case, all elements are distinct.

**Overall Auxiliary Space Complexity: O(n)**

---

## Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases | 35/35 Passed |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 20.11 MB |
| Memory Beats | 57.54% |
| Submission Date | November 28, 2026 |

*Runtime and memory measurements can vary between submissions.*

---

## What I Learned

- How to remove duplicates using `dict.fromkeys()`.
- How to sort an array in descending order using `sorted()` and `reverse=True`.
- The difference between the third unique element and the third distinct maximum.
- How Python list indexing works after sorting.
- Why understanding the exact problem statement is important before implementation.
- How to analyze failed test cases and identify logical mistakes.
- How to combine built-in Python functions to solve array problems.

## Key Takeaway

This problem taught me that **understanding the exact requirement is just as important as writing correct code**.

My initial solution removed duplicates successfully, but I overlooked the requirement to find the third *maximum*.

After debugging the failed test case and correcting the sorting logic with guidance, I obtained an accepted solution.

This experience helped me improve my problem interpretation, debugging, and array manipulation skills.

**Time Complexity:** O(n log n)  
**Auxiliary Space Complexity:** O(n)

**LeetCode Progress:** Problem 19/20 toward my first milestone.
