# LeetCode 2239 — Find Closest Number to Zero

**Difficulty:** Easy  
**Topics:** Array, Value Tracking, Absolute Values  
**Language:** Python 3  
**Problem Link:** [LeetCode #2239](https://leetcode.com/problems/find-closest-number-to-zero/)

## Problem Description

Given an integer array `nums`, return the number with the closest value to zero.

If multiple numbers have the same distance from zero, return the numerically larger number.

### Example 1

**Input:**
```python
nums = [-4, -2, 1, 4, 8]
```

**Output:**
```text
1
```

### Example 2

**Input:**
```python
nums = [2, -1, 1]
```

**Output:**
```text
1
```

**Explanation:** Both `-1` and `1` have the same distance from zero. Since `1` is numerically larger, it is returned.

---

## Approach — Absolute Value Array and Index Tracking

The approach uses an additional array to store the absolute value of every element in the original array.

Absolute values represent the distance of each number from zero, regardless of whether the number is positive or negative.

The algorithm then identifies the smallest distance while maintaining the corresponding index in the original array.

When two distances are equal, the original values are compared to select the larger number.

## Python Solution

```python
class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        copy = []

        for i in range(len(nums)):
            copy.append(abs(nums[i]))

        distance = copy[0]
        trace = 0

        for i in range(1, len(copy)):
            if copy[i] < distance:
                distance = copy[i]
                trace = i
            elif copy[i] == distance:
                if nums[i] > nums[trace]:
                    trace = i

        return nums[trace]
```

---

## Step-by-Step Explanation

### Step 1 — Calculate Absolute Values

```python
copy = []

for i in range(len(nums)):
    copy.append(abs(nums[i]))
```

Create a separate list containing the absolute value of every element.

For example:

```python
nums = [-4, -2, 1, 4, 8]
copy = [4, 2, 1, 4, 8]
```

The original array remains unchanged, preserving the signs and positions of its elements.

### Step 2 — Initialize Tracking Variables

```python
distance = copy[0]
trace = 0
```

- `distance` stores the smallest distance encountered so far.
- `trace` stores the index of the corresponding element in the original array.

Both variables initially represent the first element.

### Step 3 — Find a Smaller Distance

```python
if copy[i] < distance:
    distance = copy[i]
    trace = i
```

If the current element is closer to zero, update both the minimum distance and its corresponding index.

### Step 4 — Handle Equal Distances

```python
elif copy[i] == distance:
    if nums[i] > nums[trace]:
        trace = i
```

When two numbers have equal absolute values, compare their original values.

For example:

```python
nums = [-2, 2]
```

Both numbers have an absolute value of `2`, but positive `2` is numerically larger than `-2`.

Therefore, the index of positive `2` is selected.

### Step 5 — Return the Original Number

```python
return nums[trace]
```

The function returns the original number instead of its absolute value.

This ensures that negative numbers are returned correctly when they are closest to zero.

---

## Dry Run

**Input:**

```python
nums = [-4, -2, 1, 4, 8]
```

Absolute value array:

```python
copy = [4, 2, 1, 4, 8]
```

Initial values:

```python
distance = 4
trace = 0
```

| Index | Original Value | Absolute Value | Distance | Trace | Action |
|---|---:|---:|---:|---:|---|
| 0 | -4 | 4 | 4 | 0 | Initialization |
| 1 | -2 | 2 | 2 | 1 | Update |
| 2 | 1 | 1 | 1 | 2 | Update |
| 3 | 4 | 4 | 1 | 2 | No change |
| 4 | 8 | 8 | 1 | 2 | No change |

Final values:

```python
distance = 1
trace = 2
```

Return:

```python
nums[trace]  # 1
```

**Output:** `1`

### Dry Run — Equal Distances

```python
nums = [-2, 2]
copy = [2, 2]
```

Initial values:

```python
distance = 2
trace = 0
```

At index `1`:

- The absolute values are equal.
- The original values are compared.
- Since `2 > -2`, update `trace` to `1`.

**Output:** `2`

---

## Complexity Analysis

Let `n` represent the number of elements in the input array.

### Time Complexity — O(n)

The algorithm performs two separate traversals:

1. Creating the absolute value array — O(n).
2. Finding the closest number and handling equal distances — O(n).

Total complexity:

O(n) + O(n) = O(2n) = O(n)

**Final Time Complexity: O(n)**

### Auxiliary Space Complexity — O(n)

The additional list `copy` stores the absolute values of all `n` elements.

The tracking variables require constant space.

Total auxiliary space:

O(n) + O(1) = O(n)

**Final Auxiliary Space Complexity: O(n)**

---

## Test Cases

| Input | Expected Output |
|---|---:|
| `[-4, -2, 1, 4, 8]` | 1 |
| `[2, -1, 1]` | 1 |
| `[-2, 2]` | 2 |
| `[2, -2]` | 2 |
| `[5, 4, 1]` | 1 |
| `[1, 5, 3]` | 1 |
| `[-5, -2, -7]` | -2 |
| `[0, 3, -2]` | 0 |
| `[7]` | 7 |
| `[-7]` | -7 |
| `[5, 0]` | 0 |

These cases cover positive numbers, negative numbers, equal distances, zero, single-element arrays, and different positions of the closest element.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Runtime | 11 ms |
| Runtime Beats | 9.10% |
| Memory Usage | 19.40 MB |
| Memory Beats | 8.62% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(n) |

Although the algorithm achieves linear time complexity, the additional list allocation and separate traversals introduce extra computational and memory overhead.

Runtime percentiles can also vary between submissions.

---

## Possible Optimization

The additional absolute value array is not strictly necessary.

Instead of calculating and storing the absolute values of every element beforehand, absolute values can be calculated directly while traversing the original array.

This would eliminate the need for an additional list and reduce auxiliary space complexity to O(1).

### Optimization Comparison

| Metric | Current Approach | Optimization Target |
|---|---|---|
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(n) | O(1) |
| Array Traversals | Two | One |
| Additional Array | Yes | No |

The single-traversal implementation is retained as a future optimization exercise.

---

## Key Learnings

- Understanding absolute values as distances from zero.
- Preserving original values while processing transformed data.
- Initializing tracking variables correctly using zero-based indexing.
- Maintaining the relationship between a tracked value and its corresponding index.
- Handling multiple conditions using `if` and `elif`.
- Implementing tie-breaking conditions.
- Distinguishing between numerical value and absolute value.
- Understanding why two consecutive linear loops still have O(n) time complexity.
- Recognizing that algorithms with identical time complexity can have different practical performance.
- Identifying opportunities to eliminate unnecessary data structures.

---

## Personal Reflection

My initial idea was to calculate absolute values directly while traversing the original array.

However, implementing all the tracking conditions together was challenging. Therefore, I separated the problem into two stages: calculating absolute values and identifying the closest number.

This made the implementation easier to understand and debug.

The main challenges were correctly initializing the tracking variables, updating the selected index, and separating smaller-distance comparisons from equal-distance comparisons.

My next objective is to implement the same logic using a single traversal with constant auxiliary space.

This problem strengthened my understanding of array traversal, minimum-value tracking, conditional reasoning, and the importance of translating an idea into a correct implementation.