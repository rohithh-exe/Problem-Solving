# 896. Monotonic Array

**Difficulty:** Easy  
**Topic:** Array, Iteration  
**Language:** Python  
**Problem Link:** https://leetcode.com/problems/monotonic-array/

---

## Problem Description

Given an integer array `nums`, return `True` if the array is monotonic. Otherwise, return `False`.

An array is **monotonic** if it is either:

- **Monotone increasing (non-decreasing):** Every element is greater than or equal to the previous element.
- **Monotone decreasing (non-increasing):** Every element is less than or equal to the previous element.

Equal adjacent elements are allowed.

### Examples

**Example 1**

```python
Input: nums = [1, 2, 2, 3]
Output: True
```

The array is non-decreasing.

**Example 2**

```python
Input: nums = [6, 5, 4, 4]
Output: True
```

The array is non-increasing.

**Example 3**

```python
Input: nums = [1, 3, 2]
Output: False
```

The array first increases and then decreases, so it is not monotonic.

---

## My Initial Approach

My initial idea was to use a `for` loop to compare adjacent elements.

I understood that I needed to check whether the array followed an increasing or decreasing order.

### My Initial Implementation

```python
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        result = False
        for i in range(len(nums)-1):
            if nums[i] > nums[i + 1]:
                return True
            if nums[i] < nums[i + 1]:
                return True
```

### Mistake in My Implementation

I returned `True` immediately after finding one increasing or decreasing pair.

However, **one valid comparison does not guarantee that the entire array is monotonic**.

Consider:

```python
nums = [1, 3, 2]
```

My initial code checks:

```python
1 < 3  # True
```

It immediately returns `True`, without checking the remaining elements.

But the next comparison is:

```python
3 > 2  # True
```

The direction changes, so the correct answer is `False`.

I also initialized `result = False` but never used it.

**What I learned:** When checking a property of an entire array, I should not return `True` based on just one element or comparison.

---

## Corrected Approach — Tracking Two Possibilities

After reviewing my implementation, I learned to track two Boolean variables:

```python
increasing = True
decreasing = True
```

Initially, both possibilities are considered valid.

While traversing the array:

1. Compare each element with the next element.
2. If the current element is greater than the next element, set `increasing = False`.
3. If the current element is less than the next element, set `decreasing = False`.
4. Continue checking the remaining adjacent elements.
5. Return `increasing or decreasing`.

If either possibility remains valid, the array is monotonic.

---

## Python Solution

```python
class Solution:
    def isMonotonic(self, nums: list[int]) -> bool:
        increasing = True
        decreasing = True

        for i in range(len(nums) - 1):
            if nums[i] > nums[i + 1]:
                increasing = False

            if nums[i] < nums[i + 1]:
                decreasing = False

        return increasing or decreasing
```

*This is the corrected implementation learned through guided explanation, rather than an independently submitted solution.*

---

## Step-by-Step Dry Run

**Input:**

```python
nums = [1, 2, 3, 2]
```

### Step 1 — Initialize Variables

```python
increasing = True
decreasing = True
```

### Step 2 — Traverse the Array

| Iteration | Comparison | increasing | decreasing |
|---|---|---|---|
| Initial | — | True | True |
| i = 0 | 1 < 2 | True | False |
| i = 1 | 2 < 3 | True | False |
| i = 2 | 3 > 2 | False | False |

### Step 3 — Return the Result

```python
return increasing or decreasing
```

Substituting the values:

```python
return False or False
```

**Output:**

```python
False
```

The array is not monotonic because its direction changes.

---

## Additional Test Cases

| Input | Output | Reason |
|---|---|---|
| `[1, 2, 3, 4]` | True | Non-decreasing |
| `[5, 4, 3, 2]` | True | Non-increasing |
| `[1, 1, 1]` | True | Both conditions remain valid |
| `[1, 3, 2]` | False | Direction changes |
| `[5, 4, 4, 2]` | True | Non-increasing with equal values |
| `[1]` | True | A single element is monotonic |

---

## Complexity Analysis

### Time Complexity — O(n)

The algorithm traverses the array once, comparing each element with the next element.

For an array containing `n` elements, the loop performs `n - 1` iterations.

Therefore:

**Time Complexity: O(n)**

### Space Complexity — O(1)

The algorithm uses only two Boolean variables:

```python
increasing = True
decreasing = True
```

No additional array or data structure is created.

Therefore:

**Auxiliary Space Complexity: O(1)**

---

## What I Learned

- How to compare adjacent elements using array indices.
- How to use Boolean variables to track conditions throughout a loop.
- Why returning `True` too early can produce incorrect results.
- How to handle equal adjacent elements.
- How to combine conditions using the `or` operator.
- How to debug an algorithm by dry-running a counterexample.
- How to translate array-comparison logic into an implementation.

## Key Takeaway

This problem helped me recognize an important difference between **checking one comparison and checking a property of the entire array**.

My initial reasoning about comparing adjacent elements was correct, but I struggled with maintaining the result across iterations.

Through guided implementation, I learned how Boolean flags can track whether an array remains non-decreasing or non-increasing.

**Time Complexity:** O(n)  
**Auxiliary Space Complexity:** O(1)

**Learning Progress:** Problem #18 in my journey toward the first 20-problem milestone.
