# LeetCode 2574 — Left and Right Sum Differences

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 2574 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Prefix Sum, Running Sum |
| Status | Accepted |
| Date Solved | December 22, 2026 |
| Problem Link | [Left and Right Sum Differences](https://leetcode.com/problems/left-and-right-sum-differences/) |

## Problem Statement

Given an integer array `nums`, return an array `answer` where each element represents the absolute difference between the sum of elements to its left and the sum of elements to its right.

The current element must not be included in either sum.

If there are no elements on one side, the corresponding sum is zero.

```text
answer[i] = abs(leftSum[i] - rightSum[i])
```

## Examples

### Example 1

```python
Input: nums = [10,4,8,3]
Output: [15,1,11,22]
```

### Example 2

```python
Input: nums = [1]
Output: [0]
```

## Constraints

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 100000`

---

## Approach 1 — Separate Left and Right Sum Arrays

### Initial Thought Process

Initially, I struggled to identify an approach to this problem.

After understanding how left and right sums are calculated, I decided to create separate lists to store both sums.

My idea was to calculate the cumulative sum of elements during traversal and use the total array sum to determine the right sum.

Finally, I compared the corresponding values from both lists and stored their absolute differences in a result list.

I developed the implementation independently after receiving the initial conceptual explanation.

## Original Implementation

```python
nums = [10,4,8,3]
left = []
right = []
res = []
lt = 0
rt = 0
total = 0

for i in range(len(nums)):
    left.append(total)
    total += nums[i]

for i in range(len(nums)):
    rt += nums[i]
    right.append(total - rt)

for i in range(len(nums)):
    res.append(abs(left[i] - right[i]))

print(res)
```

## Variables Used

| Variable | Purpose |
|---|---|
| `left` | Stores the sum of elements before each index |
| `right` | Stores the sum of elements after each index |
| `res` | Stores the final absolute differences |
| `total` | Initially calculates cumulative sums and eventually stores the total array sum |
| `rt` | Stores the cumulative sum including the current element |
| `lt` | Unused variable from the initial implementation |
| `i` | Current traversal index |

## Algorithm

1. Initialize the left, right and result lists.
2. Traverse the array and store the running sum before adding the current element.
3. After the first traversal, `total` contains the sum of the entire array.
4. Traverse the array again and calculate the cumulative sum including the current element.
5. Subtract this cumulative sum from `total` to obtain the right sum.
6. Traverse both calculated lists and find their absolute differences.
7. Store the differences in the result list.

---

## Dry Run — Original Approach

### Input

```python
nums = [10,4,8,3]
```

### Phase 1 — Calculate Left Sums

Initially:

```python
left = []
total = 0
```

The current running sum is appended before adding the current element.

| `i` | Current Element | Total Before | Left After Append | Total After Addition |
|---:|---:|---:|---|---:|
| 0 | 10 | 0 | `[0]` | 10 |
| 1 | 4 | 10 | `[0,10]` | 14 |
| 2 | 8 | 14 | `[0,10,14]` | 22 |
| 3 | 3 | 22 | `[0,10,14,22]` | 25 |

After the first loop:

```python
left = [0,10,14,22]
total = 25
```

### Phase 2 — Calculate Right Sums

Initially:

```python
rt = 0
right = []
total = 25
```

The current element is added to `rt` before calculating the right sum.

```python
rt += nums[i]
right.append(total - rt)
```

| `i` | Current Element | `rt` Before | `rt` After | `total - rt` | Right Array |
|---:|---:|---:|---:|---:|---|
| 0 | 10 | 0 | 10 | 15 | `[15]` |
| 1 | 4 | 10 | 14 | 11 | `[15,11]` |
| 2 | 8 | 14 | 22 | 3 | `[15,11,3]` |
| 3 | 3 | 22 | 25 | 0 | `[15,11,3,0]` |

After the second loop:

```python
right = [15,11,3,0]
```

### Phase 3 — Calculate Absolute Differences

```python
for i in range(len(nums)):
    res.append(abs(left[i] - right[i]))
```

| `i` | Left Sum | Right Sum | Calculation | Result Array |
|---:|---:|---:|---|---|
| 0 | 0 | 15 | `abs(0 - 15) = 15` | `[15]` |
| 1 | 10 | 11 | `abs(10 - 11) = 1` | `[15,1]` |
| 2 | 14 | 3 | `abs(14 - 3) = 11` | `[15,1,11]` |
| 3 | 22 | 0 | `abs(22 - 0) = 22` | `[15,1,11,22]` |

### Final Output

```python
[15,1,11,22]
```

## Complexity Analysis — Original Approach

### Time Complexity

The implementation contains three consecutive loops.

```text
Left sum calculation:  O(n)
Right sum calculation: O(n)
Difference calculation: O(n)

Total = O(n) + O(n) + O(n)
      = O(3n)
      = O(n)
```

**Time Complexity: O(n)**

### Space Complexity

Three lists containing `n` elements are created.

```text
left  = O(n)
right = O(n)
res   = O(n)
```

**Auxiliary Space Excluding Output: O(n)**

**Space Including Output: O(n)**

My original implementation was logically correct, but it required additional storage for both left and right sums.

---

## Approach 2 — Optimized Running Sums

### Optimization Thought Process

After completing my original implementation, I understood that storing every left and right sum was unnecessary.

Only the left and right sums corresponding to the current index are required.

With guidance, I learned how to replace both additional lists with two running variables.

The total sum initially represents the sum of the entire array.

During traversal, subtracting the current element from the remaining total gives the right sum.

The left sum is updated after calculating the difference.

This removes the need for separate left and right sum arrays.

## Variables Used

| Variable | Initial Value | Purpose |
|---|---|---|
| `total` | `sum(nums)` | Tracks the remaining sum |
| `left` | 0 | Tracks the sum of previously processed elements |
| `res` | Empty list | Stores the final differences |
| `i` | 0 | Current traversal index |

## Algorithm

1. Calculate the total sum of the array.
2. Initialize `left = 0` and an empty result list.
3. Traverse the array.
4. Subtract the current element from `total`.
5. Calculate the absolute difference between `left` and `total`.
6. Append the difference to the result list.
7. Add the current element to `left`.
8. Return the result list after completing the traversal.

## Optimized Python Solution

```python
class Solution:
    def leftRightDifference(self, nums: list[int]) -> list[int]:
        total = sum(nums)
        left = 0
        res = []

        for i in range(len(nums)):
            total -= nums[i]
            res.append(abs(left - total))
            left += nums[i]

        return res
```

---

## Complete Step-by-Step Dry Run — Optimized Approach

### Input

```python
nums = [10,4,8,3]
```

### Initialization

```python
total = sum(nums)
```

Calculation:

```text
total = 10 + 4 + 8 + 3
total = 25
```

Initialize the remaining variables:

```python
left = 0
res = []
```

The loop executes:

```python
for i in range(len(nums)):
```

Since the array length is four, the loop processes indices `0`, `1`, `2` and `3`.

### Iteration 1

Current state:

```python
i = 0
nums[i] = 10
total = 25
left = 0
res = []
```

**Step 1 — Calculate the right sum**

```text
total -= nums[i]

total = 25 - 10
total = 15
```

**Step 2 — Calculate the absolute difference**

```text
abs(left - total)

abs(0 - 15)

abs(-15) = 15
```

Append the result:

```python
res = [15]
```

**Step 3 — Update the left sum**

```text
left += nums[i]

left = 0 + 10
left = 10
```

State after iteration:

```python
total = 15
left = 10
res = [15]
```

---

### Iteration 2

Current state:

```python
i = 1
nums[i] = 4
total = 15
left = 10
res = [15]
```

**Step 1 — Calculate the right sum**

```text
total = 15 - 4
total = 11
```

**Step 2 — Calculate the absolute difference**

```text
abs(10 - 11)

abs(-1) = 1
```

Append the result:

```python
res = [15,1]
```

**Step 3 — Update the left sum**

```text
left = 10 + 4
left = 14
```

State after iteration:

```python
total = 11
left = 14
res = [15,1]
```

---

### Iteration 3

Current state:

```python
i = 2
nums[i] = 8
total = 11
left = 14
res = [15,1]
```

**Step 1 — Calculate the right sum**

```text
total = 11 - 8
total = 3
```

**Step 2 — Calculate the absolute difference**

```text
abs(14 - 3)

abs(11) = 11
```

Append the result:

```python
res = [15,1,11]
```

**Step 3 — Update the left sum**

```text
left = 14 + 8
left = 22
```

State after iteration:

```python
total = 3
left = 22
res = [15,1,11]
```

---

### Iteration 4

Current state:

```python
i = 3
nums[i] = 3
total = 3
left = 22
res = [15,1,11]
```

**Step 1 — Calculate the right sum**

```text
total = 3 - 3
total = 0
```

There are no elements to the right of the final index.

**Step 2 — Calculate the absolute difference**

```text
abs(22 - 0)

abs(22) = 22
```

Append the result:

```python
res = [15,1,11,22]
```

**Step 3 — Update the left sum**

```text
left = 22 + 3
left = 25
```

State after iteration:

```python
total = 0
left = 25
res = [15,1,11,22]
```

### Loop Termination

All four indices have been processed.

```python
return res
```

### Final Output

```python
[15,1,11,22]
```

## Complete Execution Table

| `i` | Current | Total Before | Left Before | Total After Subtraction | Difference | Left After | Result |
|---:|---:|---:|---:|---:|---:|---:|---|
| 0 | 10 | 25 | 0 | 15 | 15 | 10 | `[15]` |
| 1 | 4 | 15 | 10 | 11 | 1 | 14 | `[15,1]` |
| 2 | 8 | 11 | 14 | 3 | 11 | 22 | `[15,1,11]` |
| 3 | 3 | 3 | 22 | 0 | 22 | 25 | `[15,1,11,22]` |

---

## Visual Representation

```text
Original array:

Index:        0    1    2    3
nums:       [10,   4,   8,   3]

Left sums:  [ 0,  10,  14,  22]

Right sums: [15,  11,   3,   0]

Difference: [15,   1,  11,  22]
```

### Running Sum Transformation

```text
Initial total = 25

Current: 10

Left = 0
Right = 25 - 10 = 15
Difference = 15

--------------------------------

Current: 4

Left = 10
Right = 15 - 4 = 11
Difference = 1

--------------------------------

Current: 8

Left = 14
Right = 11 - 8 = 3
Difference = 11

--------------------------------

Current: 3

Left = 22
Right = 3 - 3 = 0
Difference = 22
```

## Understanding Prefix and Suffix Sums

A prefix sum represents the cumulative sum of elements from the beginning of an array.

For example:

```python
nums = [10,4,8,3]
```

Inclusive prefix sums:

```python
[10,14,22,25]
```

The problem requires excluding the current element.

Therefore, the required left sums are:

```python
[0,10,14,22]
```

Similarly, inclusive suffix sums represent cumulative sums from the current position to the end of the array.

```python
[25,15,11,3]
```

After excluding the current element, the required right sums are:

```python
[15,11,3,0]
```

The optimized implementation calculates these exclusive sums dynamically instead of storing them in separate arrays.

## Why the Order of Operations Matters

The order of these three statements is important:

```python
total -= nums[i]
res.append(abs(left - total))
left += nums[i]
```

The current element must first be removed from the remaining total.

At this point, `total` contains only the elements to the right.

The current element must be added to `left` only after calculating the difference.

Otherwise, the current element would incorrectly be included in the left sum.

## Why `abs()` Is Required

The difference between the left and right sums can be negative.

For example:

```python
left = 10
right = 11
```

Without absolute value:

```python
left - right = -1
```

Using `abs()`:

```python
abs(left - right) = 1
```

The problem requires the absolute difference, so every result must be non-negative.

---

## Correctness of the Optimized Algorithm

### Initialization

Before processing the first element:

- `left` is zero because no elements exist before the first index.
- `total` contains the sum of all elements.

### Maintaining the Running Sums

Before each iteration, `left` contains the sum of all previously processed elements.

The variable `total` contains the sum of the current element and all unprocessed elements to its right.

Subtracting the current element makes `total` equal to the required right sum.

Therefore:

```python
abs(left - total)
```

Correctly calculates the difference for the current index.

After calculating the result, adding the current element to `left` prepares the running sum for the next iteration.

### Termination

Every array index is processed exactly once during the result-building loop.

Each calculated difference is appended in its original index order.

Therefore, the returned list contains the correct absolute differences for every element.

---

## Complexity Analysis — Optimized Approach

### Time Complexity

Calculating the total sum requires linear time.

```python
total = sum(nums)
```

```text
O(n)
```

The result-building loop also requires linear time.

```python
for i in range(len(nums)):
```

Each iteration performs a constant number of arithmetic operations and an amortized constant-time append.

```text
O(n)
```

Combining both operations:

```text
T(n) = O(n) + O(n)
     = O(2n)
     = O(n)
```

**Final Time Complexity: O(n)**

### Space Complexity

The implementation uses a fixed number of working variables:

```python
total
left
i
```

These require constant auxiliary space.

The result list contains `n` elements, but it is the required output.

```text
Working variables: O(1)
Output array: O(n)
```

**Auxiliary Space Excluding Output: O(1)**

**Space Including Output: O(n)**

### Complexity Comparison

| Metric | Original Approach | Optimized Approach |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space Excluding Output | O(n) | O(1) |
| Space Including Output | O(n) | O(n) |
| Array Traversals | 3 | 2, including `sum()` |
| Separate Left Sum List | Required | Not required |
| Separate Right Sum List | Required | Not required |
| Original Array Modified | No | No |

The optimization reduces unnecessary memory usage without changing the linear time complexity.

---

## Edge Cases

| Input | Expected Output | Scenario |
|---|---|---|
| `[1]` | `[0]` | Single element |
| `[1,2]` | `[2,1]` | Two elements |
| `[1,2,3]` | `[5,2,3]` | Increasing values |
| `[3,2,1]` | `[3,2,5]` | Decreasing values |
| `[5,5,5]` | `[10,0,10]` | Equal elements |
| `[1,1,1,1]` | `[3,1,1,3]` | Repeated values |
| `[10,4,8,3]` | `[15,1,11,22]` | Standard example |
| `[100000,100000]` | `[100000,100000]` | Maximum element values |

## Additional Dry Run — Single Element

```python
nums = [5]
total = 5
left = 0
res = []
```

| Operation | Result |
|---|---|
| `total -= 5` | 0 |
| `abs(0 - 0)` | 0 |
| Append difference | `[0]` |
| `left += 5` | 5 |

Final output:

```python
[0]
```

Both the left and right sums are zero because there are no neighboring elements.

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 53/53 |
| Runtime | 2 ms |
| Runtime Beats | 77.20% |
| Memory Usage | 19.38 MB |
| Memory Beats | 51.24% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Excluding Output | O(1) |
| Space Including Output | O(n) |
| Submission Date | December 22, 2026 |
| Submission Time | 10:14 PM |

The submission statistics correspond to the optimized running-sum implementation.

## Performance Analysis

The optimized solution passed all 53 test cases with a runtime of 2 ms and memory usage of 19.38 MB.

By replacing the separate left and right sum arrays with running variables, the implementation reduces auxiliary space from O(n) to O(1), excluding the output.

LeetCode runtime and memory measurements may vary between submissions.

---

## Comparison With Possible Approaches

| Approach | Time Complexity | Auxiliary Space Excluding Output |
|---|---|---|
| Recalculating both sums for every index | O(n²) | O(1) using direct loops |
| Separate left and right sum arrays | O(n) | O(n) |
| Optimized running sums | O(n) | O(1) |

The running-sum approach achieves optimal asymptotic time complexity while avoiding unnecessary intermediate arrays.

## Connection With Previously Solved Problems

| Problem | Related Concept |
|---|---|
| #1480 — Running Sum of 1D Array | Cumulative sum calculation |
| #1732 — Find the Highest Altitude | Running sum and maximum tracking |
| #1672 — Richest Customer Wealth | Sum calculation |
| #2574 — Left and Right Sum Differences | Prefix and suffix sum calculation |

This problem helped me understand how cumulative sums can be used for more than simply calculating running totals.

---

## Mistakes and Improvements

My original implementation was correct, but there were opportunities for improvement.

| Observation | Improvement |
|---|---|
| Created a separate left sum array | Replaced it with a running left sum |
| Created a separate right sum array | Used a decreasing remaining total |
| Used three separate loops | Combined difference calculation with running-sum updates |
| Declared an unused variable `lt` | Removed unnecessary variable |
| Required O(n) auxiliary space | Reduced it to O(1), excluding output |

## Concepts Used

- **Array traversal:** Processing elements sequentially using indices.
- **Prefix sum:** Calculating the sum of preceding elements.
- **Suffix sum:** Calculating the sum of succeeding elements.
- **Running sum:** Maintaining cumulative values without storing every intermediate result.
- **Absolute difference:** Using `abs()` to obtain a non-negative difference.
- **Space optimization:** Replacing intermediate arrays with constant-space variables.
- **Sequential operations:** Updating variables in the correct order.

## Key Learnings

- Understanding prefix and suffix sums.
- Excluding the current element from both sums.
- Calculating right sums using the total array sum.
- Maintaining cumulative sums during traversal.
- Understanding why the order of updates matters.
- Replacing additional arrays with running variables.
- Recognizing that consecutive loops maintain linear time complexity.
- Distinguishing auxiliary space from required output space.
- Optimizing memory usage without changing time complexity.

## Personal Takeaway

Initially, I found it difficult to develop an approach because I had not systematically practiced prefix and suffix sum problems.

After understanding the basic concept, I independently implemented a solution using separate left and right sum arrays.

I also correctly identified its O(n) time and O(n) auxiliary space complexities.

With guidance, I learned that maintaining two running variables was sufficient to calculate the required differences.

The original implementation helped me understand how cumulative sums work, while the optimized implementation introduced a more memory-efficient way to apply the same concept.

I need to practice similar problems independently to strengthen my understanding of running sums and space optimization.

## Conclusion

I completed Left and Right Sum Differences using two approaches.

My original approach used separate arrays to store left and right sums. The optimized approach eliminated these additional arrays by maintaining running sums.

The final submitted implementation achieved:

- **Time Complexity:** O(n)
- **Auxiliary Space Excluding Output:** O(1)
- **Space Including Output:** O(n)
- **Test Cases Passed:** 53/53
- **Submission Status:** Accepted

This problem strengthened my understanding of array traversal, accumulation, prefix sums, suffix sums and space optimization.