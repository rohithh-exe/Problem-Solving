# LeetCode 1913 — Maximum Product Difference Between Two Pairs

**Difficulty:** Easy  
**Topics:** Array, Sorting, Maximum and Minimum Tracking  
**Language:** Python 3  
**Problem Link:** [LeetCode #1913](https://leetcode.com/problems/maximum-product-difference-between-two-pairs/)

## Problem Description

Given an integer array `nums`, find four distinct indices corresponding to four elements such that the product difference between two pairs is maximized.

The product difference between two pairs `(a, b)` and `(c, d)` is defined as:

`(a × b) - (c × d)`

Return the maximum possible product difference.

### Example 1

**Input:**
```python
nums = [5, 6, 2, 7, 4]
```

**Output:**
```text
34
```

**Explanation:**

- Maximum product = 7 × 6 = 42
- Minimum product = 2 × 4 = 8
- Maximum product difference = 42 − 8 = 34

### Example 2

**Input:**
```python
nums = [4, 2, 5, 9, 7, 4, 8]
```

**Output:**
```text
64
```

**Explanation:**

- Maximum product = 9 × 8 = 72
- Minimum product = 2 × 4 = 8
- Maximum product difference = 72 − 8 = 64

---

## Approach — Sorting and Extreme Value Selection

The approach uses sorting to identify the two largest and two smallest elements in the array.

Since the problem contains only positive integers, multiplying the two largest elements produces the maximum pair product, while multiplying the two smallest elements produces the minimum pair product.

Subtracting the minimum product from the maximum product gives the required result.

### Algorithm

1. Sort the array in ascending order.
2. Access the two largest elements using negative indexing.
3. Multiply them to calculate the maximum product.
4. Access the two smallest elements using indices `0` and `1`.
5. Multiply them to calculate the minimum product.
6. Return the difference between the maximum and minimum products.

## Python Solution

```python
class Solution:
    def maxProductDifference(self, nums: list[int]) -> int:
        nums.sort()
        maximum = nums[-1] * nums[-2]
        minimum = nums[0] * nums[1]
        return maximum - minimum
```

---

## Step-by-Step Explanation

### Step 1 — Sort the Array

```python
nums.sort()
```

Sorting arranges the elements in ascending order.

For example:

```python
nums = [5, 6, 2, 7, 4]
```

After sorting:

```python
nums = [2, 4, 5, 6, 7]
```

The smallest elements are positioned at the beginning, and the largest elements are positioned at the end.

### Step 2 — Calculate the Maximum Product

```python
maximum = nums[-1] * nums[-2]
```

Negative indexing allows access to elements from the end of a list.

- `nums[-1]` represents the largest element.
- `nums[-2]` represents the second-largest element.

For the sorted array:

```python
maximum = 7 * 6
maximum = 42
```

### Step 3 — Calculate the Minimum Product

```python
minimum = nums[0] * nums[1]
```

The first two elements represent the smallest and second-smallest values.

```python
minimum = 2 * 4
minimum = 8
```

### Step 4 — Return the Product Difference

```python
return maximum - minimum
```

The final result is:

```python
42 - 8 = 34
```

---

## Dry Run

**Input:**

```python
nums = [5, 6, 2, 7, 4]
```

| Step | Operation | Result |
|---|---|---|
| 1 | Sort the array | `[2, 4, 5, 6, 7]` |
| 2 | Find largest element | 7 |
| 3 | Find second-largest element | 6 |
| 4 | Calculate maximum product | 42 |
| 5 | Find smallest element | 2 |
| 6 | Find second-smallest element | 4 |
| 7 | Calculate minimum product | 8 |
| 8 | Calculate product difference | 34 |

**Final Output:** `34`

---

## Complexity Analysis

Let `n` represent the number of elements in the array.

### Time Complexity — O(n log n)

- Sorting the array takes O(n log n) time in the worst case.
- Accessing elements using indices takes O(1) time.
- Multiplication and subtraction take O(1) time.

Therefore:

O(n log n) + O(1) = O(n log n)

**Final Time Complexity: O(n log n)**

### Auxiliary Space Complexity — O(n)

Python's `sort()` method modifies the original list without creating a separate sorted list.

However, Python uses Timsort, which can require O(n) temporary auxiliary space in the worst case.

The remaining variables require constant space.

**Final Auxiliary Space Complexity: O(n)**

---

## Test Cases

| Input | Expected Output |
|---|---:|
| `[5, 6, 2, 7, 4]` | 34 |
| `[4, 2, 5, 9, 7, 4, 8]` | 64 |
| `[1, 2, 3, 4]` | 10 |
| `[4, 3, 2, 1]` | 10 |
| `[5, 5, 5, 5]` | 0 |
| `[1, 1, 10, 10]` | 99 |
| `[1, 2, 2, 3]` | 4 |
| `[10, 20, 30, 40]` | 1000 |

These test cases cover sorted arrays, reverse-sorted arrays, duplicate elements, identical values, and minimum-length inputs.

---

## Possible Optimization — Linear Traversal

Sorting is not strictly necessary because the problem only requires four specific values:

- Largest element
- Second-largest element
- Smallest element
- Second-smallest element

These four values can be tracked during a single traversal of the array.

### Complexity Comparison

| Metric | Sorting Approach | Optimization Target |
|---|---|---|
| Time Complexity | O(n log n) | O(n) |
| Auxiliary Space | O(n) | O(1) |
| Sorting Required | Yes | No |
| Original Array Modified | Yes | Not necessary |

The linear-time implementation is reserved for a future practice exercise involving multiple-variable tracking.

---

## Key Learnings

- Using sorting to identify extreme values.
- Accessing elements through positive and negative indexing.
- Understanding maximum and minimum pair products.
- Recognizing how input constraints influence algorithm design.
- Understanding the difference between in-place sorting and constant auxiliary space.
- Identifying unnecessary sorting operations.
- Recognizing opportunities for linear-time optimization.
- Understanding how multiple tracked values can replace sorting.

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Difficulty:** Easy

This problem reinforces the concepts of extreme-value selection and order-based reasoning.

The next objective is to implement the same solution without sorting by maintaining the two largest and two smallest values during a single traversal.

---

## Conclusion

The sorting-based approach provides a straightforward solution to the maximum product difference problem.

By arranging the array in ascending order, the required four elements can be accessed directly and used to calculate the result.

Although this approach is correct, further optimization can reduce the time complexity from O(n log n) to O(n) and the auxiliary space complexity from O(n) to O(1).