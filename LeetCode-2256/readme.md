# LeetCode 2256 – Minimum Average Difference

## 1. Problem Overview

**Difficulty:** Medium  
**Topic:** Arrays, Prefix Sum, Running Sum  
**Language:** Python  
**Status:** Accepted

### Problem Description

Given an integer array `nums` of length `n`, find an index where the absolute difference between the average of the elements on the left and the average of the elements on the right is minimum.

For every possible index `i`:

- The left subarray contains elements from index `0` to `i`, including the current element.
- The right subarray contains elements from index `i + 1` to `n - 1`.
- If the right subarray is empty, its average is considered `0`.
- Average calculations must use integer division.
- If multiple indices produce the same minimum difference, return the smallest index.

The required result is the index that produces the minimum average difference.

### Example

**Input:**

```python
nums = [2, 5, 3, 9, 5, 3]
```

**Output:**

```python
3
```

At index `3`:

- Left subarray: `[2, 5, 3, 9]`
- Right subarray: `[5, 3]`
- Left average: `19 // 4 = 4`
- Right average: `8 // 2 = 4`
- Absolute difference: `|4 - 4| = 0`

Since the difference is zero, index `3` is the answer.

---

## 2. Understanding the Approach

I approached this problem using a **running sum technique**.

The main challenge was calculating the average of two parts of the array at every index without repeatedly calculating their sums.

Instead of creating separate left and right arrays, I maintained two running sums.

### Initial observation

Consider:

```python
nums = [2, 5, 3, 9, 5, 3]
```

The total sum is:

```python
total = sum(nums)
```

Initially:

```text
total = 27
left = 0
```

As the loop moves through the array:

1. Remove the current element from `total`. It now represents the right-side sum.
2. Add the current element to `left`. It now represents the left-side sum.
3. Calculate the left and right averages.
4. Find the absolute difference between the averages.
5. Compare the difference with the smallest difference found so far.
6. Update the answer index when a smaller difference is found.

This allows both averages to be calculated during a single traversal.

---

## 3. Variables Used

| Variable | Purpose |
|---|---|
| `total` | Stores the sum of the elements that remain on the right side. |
| `left` | Maintains the running sum of the left subarray. |
| `rd` | Tracks the number of elements on the right side. |
| `minimum` | Stores the index that currently produces the minimum difference. |
| `minimum_diff` | Stores the smallest difference found so far. |
| `current` | Stores the difference calculated at the current index. |
| `i` | Represents the current index being processed. |

### Why use `minimum_diff = float('inf')`?

Initially, we don't know what the minimum difference will be.

Therefore, I initialize it with infinity:

```python
minimum_diff = float('inf')
```

The first calculated difference will always be smaller than infinity.

Whenever a smaller difference is found, both the minimum difference and its corresponding index are updated.

### Why compare with `minimum_diff` instead of `current`?

My initial implementation had a mistake in the comparison logic.

I was comparing the current difference with itself:

```python
if current < current:
```

This condition can never be true.

I corrected the logic by maintaining a separate variable:

```python
if current < minimum_diff:
    minimum_diff = current
    minimum = i
```

Now the program correctly tracks the smallest difference found throughout the traversal.

---

## 4. Python Implementation

```python
class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        rd = len(nums)
        minimum = 0
        minimum_diff = float('inf')

        for i in range(len(nums)):
            total -= nums[i]
            left += nums[i]
            rd -= 1

            if rd == 0:
                rd = 1

            current = abs((left // (i + 1)) - (total // rd))

            if current < minimum_diff:
                minimum_diff = current
                minimum = i

        return minimum
```

---

## 5. Step-by-Step Execution

Let's understand how the program works with the example:

```python
nums = [2, 5, 3, 9, 5, 3]
```

### Initial values

```text
total = 27
left = 0
rd = 6
minimum = 0
minimum_diff = infinity
```

### Iteration 1 – Index 0

Current element:

```text
nums[0] = 2
```

Update the right sum:

```text
total = 27 - 2 = 25
```

Update the left sum:

```text
left = 0 + 2 = 2
```

Update the right element count:

```text
rd = 6 - 1 = 5
```

Calculate the averages:

```text
Left average  = 2 // 1 = 2
Right average = 25 // 5 = 5
```

Calculate the difference:

```text
current = |2 - 5| = 3
```

Since `3` is smaller than infinity:

```text
minimum_diff = 3
minimum = 0
```

### Iteration 2 – Index 1

Current element:

```text
nums[1] = 5
```

Updated values:

```text
total = 25 - 5 = 20
left = 2 + 5 = 7
rd = 5 - 1 = 4
```

Calculate averages:

```text
Left average  = 7 // 2 = 3
Right average = 20 // 4 = 5
```

Difference:

```text
current = |3 - 5| = 2
```

Since `2` is smaller than the previous minimum of `3`:

```text
minimum_diff = 2
minimum = 1
```

### Iteration 3 – Index 2

Current element:

```text
nums[2] = 3
```

Updated values:

```text
total = 20 - 3 = 17
left = 7 + 3 = 10
rd = 4 - 1 = 3
```

Calculate averages:

```text
Left average  = 10 // 3 = 3
Right average = 17 // 3 = 5
```

Difference:

```text
current = |3 - 5| = 2
```

The current difference equals the existing minimum.

Since the comparison uses `<` rather than `<=`, the previously recorded index remains unchanged.

```text
minimum_diff = 2
minimum = 1
```

### Iteration 4 – Index 3

Current element:

```text
nums[3] = 9
```

Updated values:

```text
total = 17 - 9 = 8
left = 10 + 9 = 19
rd = 3 - 1 = 2
```

Calculate averages:

```text
Left average  = 19 // 4 = 4
Right average = 8 // 2 = 4
```

Difference:

```text
current = |4 - 4| = 0
```

A difference of zero is smaller than the previous minimum.

Therefore:

```text
minimum_diff = 0
minimum = 3
```

### Iteration 5 – Index 4

Current element:

```text
nums[4] = 5
```

Updated values:

```text
total = 8 - 5 = 3
left = 19 + 5 = 24
rd = 2 - 1 = 1
```

Calculate averages:

```text
Left average  = 24 // 5 = 4
Right average = 3 // 1 = 3
```

Difference:

```text
current = |4 - 3| = 1
```

The existing minimum is zero, so no update is required.

```text
minimum_diff = 0
minimum = 3
```

### Iteration 6 – Index 5

Current element:

```text
nums[5] = 3
```

Updated values:

```text
total = 3 - 3 = 0
left = 24 + 3 = 27
rd = 1 - 1 = 0
```

At this point, the right subarray is empty.

The problem defines its average as zero.

To avoid division by zero, the implementation changes `rd` to `1`:

```python
if rd == 0:
    rd = 1
```

Calculate averages:

```text
Left average  = 27 // 6 = 4
Right average = 0 // 1 = 0
```

Difference:

```text
current = |4 - 0| = 4
```

The minimum remains unchanged:

```text
minimum_diff = 0
minimum = 3
```

---

## 6. Complete Dry Run Table

| Index | Element | Left Sum | Right Sum | Left Avg | Right Avg | Difference | Minimum Index |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 25 | 2 | 5 | 3 | 0 |
| 1 | 5 | 7 | 20 | 3 | 5 | 2 | 1 |
| 2 | 3 | 10 | 17 | 3 | 5 | 2 | 1 |
| 3 | 9 | 19 | 8 | 4 | 4 | **0** | **3** |
| 4 | 5 | 24 | 3 | 4 | 3 | 1 | 3 |
| 5 | 3 | 27 | 0 | 4 | 0 | 4 | 3 |

**Final output:**

```text
3
```

---

## 7. Important Edge Cases

### Case 1 – Single element

```python
nums = [5]
```

There is only one possible index.

- Left average = `5`
- Right subarray is empty.
- Right average = `0`
- Difference = `5`

Output:

```text
0
```

### Case 2 – All elements are zero

```python
nums = [0, 0, 0]
```

Every possible split produces a difference of zero.

The program retains the first index because it only updates when a strictly smaller difference is found.

Output:

```text
0
```

### Case 3 – Equal minimum differences

When two or more indices produce the same minimum difference, the earliest index must be returned.

Using:

```python
if current < minimum_diff:
```

preserves the first index that achieves that minimum.

---

## 8. Complexity Analysis

### Time Complexity – O(n)

The solution performs:

- One traversal through the array using `sum(nums)` to calculate the initial total.
- One traversal to calculate the running sums and average differences.

Both operations take linear time.

Therefore:

\[
O(n) + O(n) = O(n)
\]

### Space Complexity – O(1)

The implementation uses a fixed number of variables:

- `total`
- `left`
- `rd`
- `minimum`
- `minimum_diff`
- `current`

No additional array or data structure proportional to the input size is created.

Therefore, auxiliary space complexity is:

\[
O(1)
\]

---

## 9. Problem-Solving Attribution

**Approach:** Running sum with left and right averages.

I developed the running-sum logic and implemented the solution. I needed guidance while debugging the minimum-difference tracking logic. I corrected the comparison by introducing a separate `minimum_diff` variable and updating the answer index whenever a smaller difference was found.

The final implementation was submitted successfully.

---

## 10. LeetCode Submission Results

| Metric | Result |
|---|---|
| Problem | 2256 – Minimum Average Difference |
| Difficulty | Medium |
| Language | Python 3 |
| Submission Status | Accepted |
| Test Cases Passed | 78 / 78 |
| Runtime | 111 ms |
| Runtime Percentile | Beats 89.23% |
| Memory Usage | 29.42 MB |
| Memory Percentile | Beats 58.34% |

---

## 11. Key Takeaways

Through this problem, I practised:

1. Maintaining a running sum while traversing an array.
2. Calculating left and right subarray averages without creating separate arrays.
3. Using integer division to calculate averages.
4. Handling an empty right subarray without division by zero.
5. Maintaining a minimum value and its corresponding index.
6. Preserving the earliest index when multiple positions have the same minimum difference.

**My main learning:** A separate variable should track the best result found so far. The current result must be compared against that stored minimum, not against itself.

This problem strengthened my understanding of running sums, array traversal, and tracking minimum values.