# LeetCode 2016 — Maximum Difference Between Increasing Elements

**Difficulty:** Easy  
**Topics:** Arrays, Minimum Tracking, Maximum Difference  
**Language:** Python 3  
**Problem Link:** [LeetCode #2016](https://leetcode.com/problems/maximum-difference-between-increasing-elements/)

## Problem Description

Given a zero-indexed integer array `nums`, find the maximum difference between `nums[j]` and `nums[i]` such that:

- `i < j`
- `nums[i] < nums[j]`

Return the maximum possible difference.

If no valid pair exists, return `-1`.

### Example 1

**Input:**
```python
nums = [7, 1, 5, 4]
```

**Output:**
```text
4
```

**Explanation:** The maximum valid difference is `5 - 1 = 4`.

### Example 2

**Input:**
```python
nums = [9, 4, 3, 2]
```

**Output:**
```text
-1
```

**Explanation:** No element is greater than any element preceding it.

### Example 3

**Input:**
```python
nums = [1, 5, 2, 10]
```

**Output:**
```text
9
```

**Explanation:** The maximum difference is `10 - 1 = 9`.

---

## Approach — Minimum Tracking and Maximum Difference

The approach uses a single traversal to track the smallest element encountered so far and the maximum valid difference.

Instead of sorting the array, the algorithm preserves the original order of elements to satisfy the condition `i < j`.

For each element, the algorithm either updates the minimum value or calculates a possible maximum difference.

### Algorithm

1. Initialize `mini` with the first element.
2. Initialize `diff` to `0`.
3. Traverse the array starting from index `1`.
4. If the current element is smaller than `mini`, update `mini`.
5. Otherwise, calculate the difference between the current element and `mini`.
6. Update `diff` if the newly calculated difference is greater.
7. If the final difference is `0`, return `-1`.
8. Otherwise, return the maximum difference.

## Python Solution

```python
class Solution:
    def maximumDifference(self, nums: List[int]) -> int:
        mini = nums[0]
        diff = 0

        for i in range(1, len(nums)):
            if nums[i] < mini:
                mini = nums[i]
            else:
                diff1 = nums[i] - mini
                diff = max(diff1, diff)

        if diff == 0:
            return -1

        return diff
```

---

## Step-by-Step Explanation

### Step 1 — Initialize the Tracking Variables

```python
mini = nums[0]
diff = 0
```

- `mini` stores the minimum element encountered so far.
- `diff` stores the largest difference encountered so far.

Initially, no valid increasing pair has been discovered.

### Step 2 — Traverse the Array

```python
for i in range(1, len(nums)):
```

Start from the second element because the first element is already stored in `mini`.

### Step 3 — Update the Minimum

```python
if nums[i] < mini:
    mini = nums[i]
```

Whenever a smaller element is encountered, update the minimum.

This allows future elements to potentially produce a larger difference.

### Step 4 — Calculate the Current Difference

```python
else:
    diff1 = nums[i] - mini
```

If the current element is greater than or equal to the minimum, calculate their difference.

Because the minimum was encountered earlier, the original index-order requirement is preserved.

### Step 5 — Track the Maximum Difference

```python
diff = max(diff1, diff)
```

Compare the newly calculated difference with the maximum difference found previously.

Store whichever is larger.

### Step 6 — Handle Invalid Pairs

```python
if diff == 0:
    return -1
```

If the maximum difference remains zero, no strictly increasing pair exists.

Therefore, return `-1`.

### Step 7 — Return the Result

```python
return diff
```

Return the maximum valid difference.

---

## Dry Run

**Input:**

```python
nums = [7, 1, 5, 4]
```

Initial values:

```python
mini = 7
diff = 0
```

| Index | Current Value | Minimum | Current Difference | Maximum Difference |
|---|---:|---:|---:|---:|
| 0 | 7 | 7 | — | 0 |
| 1 | 1 | 1 | — | 0 |
| 2 | 5 | 1 | 4 | 4 |
| 3 | 4 | 1 | 3 | 4 |

Final values:

```python
mini = 1
diff = 4
```

**Output:** `4`

### Dry Run — Decreasing Array

**Input:**

```python
nums = [9, 4, 3, 2]
```

| Index | Current Value | Minimum | Maximum Difference |
|---|---:|---:|---:|
| 0 | 9 | 9 | 0 |
| 1 | 4 | 4 | 0 |
| 2 | 3 | 3 | 0 |
| 3 | 2 | 2 | 0 |

Since `diff` remains `0`, the function returns `-1`.

---

## Why Sorting Does Not Work

Sorting would make it possible to identify the global minimum and maximum easily.

However, this problem requires the smaller element to appear before the larger element in the original array.

Consider:

```python
nums = [9, 4, 3, 2]
```

After sorting:

```python
nums = [2, 3, 4, 9]
```

Subtracting the smallest element from the largest would produce:

```text
9 - 2 = 7
```

But this is incorrect because `9` appears before `2` in the original array.

The correct output is `-1`.

Tracking the minimum during traversal avoids this problem by preserving the original order.

---

## Why the Algorithm Works

For any current element, the maximum possible difference involving that element is obtained by subtracting the smallest element that appeared before it.

The variable `mini` maintains this smallest preceding value.

The variable `diff` maintains the largest valid difference discovered throughout the traversal.

By considering each element as a potential larger element, the algorithm evaluates the best possible difference for every position without checking every possible pair.

Therefore, the final result represents the maximum valid difference across the entire array.

---

## Complexity Analysis

Let `n` represent the number of elements in the array.

### Time Complexity — O(n)

The algorithm traverses the array once.

During each iteration, it performs a constant number of operations:

- Comparison
- Variable assignment
- Subtraction
- Maximum calculation

Therefore:

`T(n) = O(n)`

**Final Time Complexity: O(n)**

### Auxiliary Space Complexity — O(1)

The algorithm uses a fixed number of variables:

- `mini`
- `diff`
- `diff1`
- Loop index `i`

No additional arrays or data structures are created.

The additional memory requirement remains constant regardless of input size.

**Final Auxiliary Space Complexity: O(1)**

---

## Test Cases

| Input | Expected Output |
|---|---:|
| `[7, 1, 5, 4]` | 4 |
| `[9, 4, 3, 2]` | -1 |
| `[1, 5, 2, 10]` | 9 |
| `[2, 2, 2]` | -1 |
| `[10, 1, 3]` | 2 |
| `[1, 2]` | 1 |
| `[2, 1]` | -1 |
| `[5, 1, 8, 2, 10]` | 9 |
| `[1, 1, 5]` | 4 |
| `[10, 2, 8, 1, 4]` | 6 |
| `[1, 2, 3, 4, 5]` | 4 |
| `[5, 5]` | -1 |

These cases cover increasing arrays, decreasing arrays, duplicate elements, minimum-length inputs, and changing minimum values.

---

## Approach Comparison

| Metric | Brute Force | Minimum Tracking |
|---|---|---|
| Time complexity | O(n²) | O(n) |
| Auxiliary space | O(1) | O(1) |
| Nested loops | Required | Not required |
| Preserves original order | Yes | Yes |
| Additional array | No | No |
| Efficiency | Lower | Optimal |

The brute-force approach would examine every possible pair of elements.

The minimum-tracking approach eliminates unnecessary comparisons by maintaining the smallest preceding element.

---

## Key Learnings

- Tracking minimum values during array traversal.
- Maintaining multiple variables simultaneously.
- Understanding position-dependent array conditions.
- Recognizing when sorting violates problem requirements.
- Calculating and updating running maximum differences.
- Handling duplicate elements and decreasing arrays.
- Eliminating unnecessary nested loops.
- Developing linear-time algorithms with constant auxiliary space.
- Understanding how previously encountered elements influence future calculations.

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Difficulty:** Easy

This problem introduces position-dependent value tracking, where the order of elements directly influences the result.

The same underlying pattern is useful in several other array optimization problems, including Best Time to Buy and Sell Stock.

---

## Personal Reflection

My initial thought was to sort the array and calculate the difference between the largest and smallest elements.

However, sorting violates the requirement that the smaller element must appear before the larger element.

The revised approach tracks the minimum element encountered during traversal and calculates the maximum difference dynamically.

This problem demonstrates that finding the global maximum and minimum is not always sufficient. Sometimes, the relationship between values and their original positions is equally important.

The final implementation achieves optimal linear time complexity and constant auxiliary space.

---

## Conclusion

The minimum-tracking approach solves the problem efficiently without sorting or checking every possible pair.

By maintaining the smallest preceding element and the largest difference encountered so far, the algorithm produces the correct result in a single traversal.

**Time Complexity:** O(n)  
**Auxiliary Space Complexity:** O(1)