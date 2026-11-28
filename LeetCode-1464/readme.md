# 1464. Maximum Product of Two Elements in an Array

**Difficulty:** Easy  
**Topic:** Array, Sorting  
**Language:** Python  
**Status:** Accepted  
**Problem Link:** https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/

---

## Problem Description

Given an integer array `nums`, find two elements at different indices `i` and `j` such that the following expression is maximized:

\[
(nums[i]-1)\times(nums[j]-1)
\]

Return the maximum possible product.

### Example 1

**Input:**
```python
nums = [3, 4, 5, 2]
```

**Output:**
```python
12
```

**Explanation:**

The two largest elements are `5` and `4`.

\[
(5-1)\times(4-1)=4\times3=12
\]

### Example 2

**Input:**
```python
nums = [1, 5, 4, 5]
```

**Output:**
```python
16
```

**Explanation:**

The two largest elements are `5` and `5`.

Although their values are equal, they occupy different indices, so both can be selected.

\[
(5-1)\times(5-1)=16
\]

---

## Approach 1 — My Initial Brute-Force Solution

My first idea was to use nested loops to calculate the product of every possible pair.

I stored each calculated product in a list and returned the maximum value.

### Algorithm

1. Create an empty list called `result`.
2. Use an outer loop to select the first element.
3. Use an inner loop starting at `i + 1` to select the second element.
4. Calculate `(nums[i] - 1) * (nums[j] - 1)`.
5. Append the product to `result`.
6. Return the maximum value from `result`.

### Python Implementation

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        result = []

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                result.append((nums[i] - 1) * (nums[j] - 1))

        return max(result)
```

### Dry Run

**Input:**
```python
nums = [3, 4, 5, 2]
```

| First element | Second element | Calculation | Product |
|---|---|---|---|
| 3 | 4 | 2 × 3 | 6 |
| 3 | 5 | 2 × 4 | 8 |
| 3 | 2 | 2 × 1 | 2 |
| 4 | 5 | 3 × 4 | 12 |
| 4 | 2 | 3 × 1 | 3 |
| 5 | 2 | 4 × 1 | 4 |

The result list becomes:

```python
result = [6, 8, 2, 12, 3, 4]
```

Therefore:

```python
max(result)  # 12
```

### Complexity Analysis

**Time Complexity: O(n²)**

The nested loops examine every possible pair.

The total number of pairs is:

\[
\frac{n(n-1)}{2}
\]

Therefore, the time complexity is O(n²).

**Space Complexity: O(n²)**

The `result` list stores the product of every pair, requiring O(n²) additional space.

### Initial Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Runtime | 263 ms |
| Runtime Beats | 9.54% |
| Memory | 24.40 MB |
| Memory Beats | 6.14% |

Although my solution was correct, I noticed that it performed unnecessary calculations and used extra memory.

---

## Approach 2 — My Optimized Sorting Solution

After analyzing my brute-force approach, I realized that I did not need to calculate every possible pair.

Since all elements are positive integers, the maximum product comes from the **two largest elements**.

Instead of checking every pair, I could sort the array in descending order and select the first two elements.

I discovered this optimization independently.

### Algorithm

1. Sort `nums` in descending order using `sort(reverse=True)`.
2. Select the two largest elements at indices `0` and `1`.
3. Apply the given formula.
4. Return the calculated product.

### My Accepted Python Solution

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort(reverse=True)
        return (nums[0] - 1) * (nums[1] - 1)
```

### Step-by-Step Dry Run

**Input:**
```python
nums = [3, 4, 5, 2]
```

**Step 1 — Sort in descending order**

```python
nums.sort(reverse=True)
```

The array becomes:

```python
[5, 4, 3, 2]
```

**Step 2 — Select the two largest elements**

```python
nums[0] = 5
nums[1] = 4
```

**Step 3 — Apply the formula**

\[
(5-1)\times(4-1)=4\times3=12
\]

**Final Output:**
```python
12
```

---

## Edge Case — Duplicate Maximum Values

Initially, I wondered whether I should use a set to remove duplicates.

However, I learned that this problem requires **different indices, not distinct values**.

Consider:

```python
nums = [1, 5, 4, 5]
```

After sorting:

```python
[5, 5, 4, 1]
```

The two largest elements are both `5`, but they are at different indices.

Therefore:

\[
(5-1)\times(5-1)=16
\]

**Output:**
```python
16
```

Using a set would incorrectly remove one occurrence of `5`, potentially producing the wrong answer.

### Important Lesson

**Different indices do not necessarily mean different values.**

---

## Optimized Solution Complexity

### Time Complexity — O(n log n)

Python's `sort()` uses Timsort.

In the worst case, sorting takes O(n log n) time.

Accessing the first two elements and calculating their product takes O(1) time.

**Overall Time Complexity: O(n log n)**

### Auxiliary Space Complexity — O(n)

Python's list sorting may require O(n) auxiliary space in the worst case.

The sorting operation also modifies the original input array.

**Worst-case Auxiliary Space Complexity: O(n)**

---

## Performance Comparison

| Metric | Brute Force | Sorting |
|---|---|---|
| Time Complexity | O(n²) | O(n log n) |
| Space Complexity | O(n²) | O(n) worst case |
| Runtime | 263 ms | 0 ms |
| Memory | 24.40 MB | 19.18 MB |
| Runtime Beats | 9.54% | 100.00% |
| Memory Beats | 6.14% | 71.63% |

*LeetCode runtime and memory measurements can vary between submissions. The algorithmic complexity comparison is more meaningful than individual benchmark results.*

---

## Final Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory | 19.18 MB |
| Memory Beats | 71.63% |
| Submission Date | November 28, 2026 |

---

## Further Optimization — O(n)

After completing the sorting solution, I explored another optimization.

Sorting the entire array is unnecessary when the problem only requires the two largest elements.

A possible improvement is to:

1. Traverse the array once.
2. Maintain two variables for the largest and second-largest values.
3. Update them when larger elements are encountered.
4. Calculate the product after completing the traversal.

This approach can achieve:

- **Time Complexity:** O(n)
- **Auxiliary Space Complexity:** O(1)

I understood the overall idea but encountered implementation difficulties while tracking both values correctly.

I plan to revisit this approach after more practice with variable updates and array traversal.

---

## What I Learned

- How to use nested loops to examine all possible pairs.
- Why starting the inner loop at `i + 1` avoids pairing an element with itself.
- How to identify unnecessary computations in a brute-force algorithm.
- How sorting can simplify a maximum-product problem.
- Why duplicate values can still be selected when their indices differ.
- How to compare O(n²) and O(n log n) solutions.
- How to recognize opportunities for further optimization.
- Why maintaining multiple variables correctly is important for single-pass algorithms.

## Key Takeaway

This problem helped me understand the difference between **finding a correct solution and improving its efficiency**.

I first developed a brute-force approach independently using nested loops.

After observing its performance, I realized that only the two largest elements were needed and independently implemented a sorting-based optimization.

