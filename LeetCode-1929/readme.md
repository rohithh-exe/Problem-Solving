# LeetCode 1929 — Concatenation of Array

**Difficulty:** Easy  
**Topics:** Array, Simulation  
**Language:** Python 3  
**Problem:** https://leetcode.com/problems/concatenation-of-array/

## Problem Description

Given an integer array `nums` of length `n`, create a new array `ans` of length `2 * n`.

The resulting array must contain the original array twice, in the same order.

For every index `i`:

- `ans[i] = nums[i]`
- `ans[i + n] = nums[i]`

Return the resulting array.

### Example 1

**Input:**
```python
nums = [1, 2, 1]
```

**Output:**
```python
[1, 2, 1, 1, 2, 1]
```

### Example 2

**Input:**
```python
nums = [1, 3, 2, 1]
```

**Output:**
```python
[1, 3, 2, 1, 1, 3, 2, 1]
```

---

## My Problem-Solving Journey

I explored three different ways to solve this problem using Python.

### Approach 1 — List Concatenation

My first solution used Python's `+` operator to concatenate the array with itself.

```python
class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        ans = nums + nums
        return ans
```

This solution was accepted by LeetCode.

**How it works:**

The expression `nums + nums` creates a new list containing the elements of `nums` followed by the same elements again.

For example:

```python
nums = [1, 2, 1]
ans = nums + nums

print(ans)
```

Output:

```text
[1, 2, 1, 1, 2, 1]
```

This is a simple, readable Python solution.

### Approach 2 — Manual Array Construction Using a Loop

Although my first solution was correct, I wanted to demonstrate the underlying array logic without relying on concatenation.

I independently implemented the following solution:

```python
nums = [1, 2, 1]

n = len(nums)
ans = [0] * (2 * n)

for i in range(n):
    ans[i] = nums[i]
    ans[i + n] = nums[i]

print(ans)
```

**Output:**

```text
[1, 2, 1, 1, 2, 1]
```

#### Explanation

First, calculate the original array length:

```python
n = len(nums)
```

Then, create an output array with twice as many positions:

```python
ans = [0] * (2 * n)
```

For each original element, place it in two positions:

```python
ans[i] = nums[i]
ans[i + n] = nums[i]
```

The first assignment fills the first half of the output array.

The second assignment fills the second half.

#### Dry Run

**Input:**

```python
nums = [1, 2, 1]
```

Initially:

```python
n = 3
ans = [0, 0, 0, 0, 0, 0]
```

| Iteration | i | nums[i] | Updated positions | Resulting ans |
|---|---:|---:|---|---|
| 1 | 0 | 1 | 0 and 3 | `[1, 0, 0, 1, 0, 0]` |
| 2 | 1 | 2 | 1 and 4 | `[1, 2, 0, 1, 2, 0]` |
| 3 | 2 | 1 | 2 and 5 | `[1, 2, 1, 1, 2, 1]` |

Final result:

```python
[1, 2, 1, 1, 2, 1]
```

This approach helped reinforce array indexing, output-array construction, and index calculations.

### Approach 3 — List Repetition

I also tested Python's list repetition operator.

```python
nums = [1, 2, 1]

print(2 * nums)
```

**Output:**

```text
[1, 2, 1, 1, 2, 1]
```

Multiplying a list by `2` creates a new list containing two repetitions of its elements.

This is another concise Python solution.

---

## Complexity Analysis

Let `n` be the number of elements in the input array.

### Approach 1 — `nums + nums`

**Time Complexity: O(n)**

Python copies the elements from both lists into a new list containing `2n` elements.

**Auxiliary Space Complexity: O(n)**

The resulting list stores `2n` elements.

### Approach 2 — Manual Loop

**Time Complexity: O(n)**

The loop runs `n` times, performing two constant-time assignments per iteration.

**Auxiliary Space Complexity: O(n)**

The output array contains `2n` elements.

### Approach 3 — `2 * nums`

**Time Complexity: O(n)**

Python constructs a new list containing two copies of the input elements.

**Auxiliary Space Complexity: O(n)**

The new list stores `2n` elements.

### Comparison

| Approach | Time | Auxiliary Space | Characteristics |
|---|---|---|---|
| List concatenation | O(n) | O(n) | Simple and readable |
| Manual loop | O(n) | O(n) | Demonstrates index calculations |
| List repetition | O(n) | O(n) | Concise Python syntax |

All three approaches have the same asymptotic complexity.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 92 / 92 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 19.09 MB |
| Memory Beats | 91.74% |
| Language | Python 3 |
| Submission Date | December 1, 2026 |

**Note:** These results belong to my accepted `nums + nums` submission. The manual loop and repetition approaches were tested separately in Python.

The reported runtime of `0 ms` is a measurement result, not literal zero execution time.

---

## What I Learned

1. How to concatenate two lists using the `+` operator.
2. How to repeat a list using the `*` operator.
3. How to create an output list of a specified size.
4. How to use indexing to place values at calculated positions.
5. How to construct an array using a loop rather than a built-in shortcut.
6. Why multiple implementations can have the same time and space complexity.
7. How Python shortcuts relate to the underlying algorithm.

---

## Personal Reflection

I initially solved this problem independently using Python's list concatenation operator.

Afterward, I implemented a loop-based solution to demonstrate how each element can be placed into the correct positions of a new array.

I also tested list repetition as a third approach.

The loop-based implementation helped reinforce the connection between array indices and output positions.

**Solution Classification: Independently solved.**

- Initial approach: Independent, using list concatenation.
- Loop-based implementation: Independent, after being asked to demonstrate manual construction.
- List repetition: Independently explored.

This problem reinforced my Python array fundamentals and showed that a short built-in solution and a manual algorithm can produce the same result with the same asymptotic complexity.