# LeetCode 1848 — Minimum Distance to the Target Element

**Difficulty:** Easy  
**Topics:** Array, Linear Search, Minimum Tracking  
**Language:** Python 3  
**Status:** Accepted  
**Problem Link:** [LeetCode #1848](https://leetcode.com/problems/minimum-distance-to-the-target-element/)

## Problem Description

Given an integer array `nums` and two integers `target` and `start`, find the minimum distance between the starting index and any index containing the target element.

The objective is to minimize:

`abs(i - start)`

Where:

- `i` is an index satisfying `nums[i] == target`.
- `start` is the given starting index.
- `abs()` calculates the absolute difference between the two indices.

It is guaranteed that the target exists in the array.

### Example 1

**Input:**

```python
nums = [1, 2, 3, 4, 5]
target = 5
start = 3
```

**Output:**

```text
1
```

**Explanation:**

The target `5` is located at index `4`.

Minimum distance = `abs(4 - 3) = 1`

### Example 2

**Input:**

```python
nums = [1]
target = 1
start = 0
```

**Output:**

```text
0
```

**Explanation:**

The target is already present at the starting index, so the minimum distance is zero.

### Example 3

**Input:**

```python
nums = [5, 3, 6]
target = 5
start = 2
```

**Output:**

```text
2
```

**Explanation:**

The target `5` is located at index `0`.

Minimum distance = `abs(0 - 2) = 2`

---

## Approach — Linear Traversal and Minimum Distance Tracking

The approach identifies an initial distance using the first occurrence of the target element.

The entire array is then traversed to identify every occurrence of the target and calculate its distance from the starting index.

Whenever a smaller distance is discovered, the minimum distance is updated.

This approach ensures that target elements located both before and after the starting index are considered.

### Algorithm

1. Find the index of the first occurrence of `target` using `nums.index(target)`.
2. Calculate its absolute distance from `start`.
3. Store this distance in the variable `minimum`.
4. Traverse the entire array.
5. Check whether the current element equals `target`.
6. If it matches, calculate the absolute distance between its index and `start`.
7. If the calculated distance is smaller than `minimum`, update `minimum`.
8. Return the minimum distance after completing the traversal.

---

## Python Solution — Accepted Implementation

```python
class Solution:
    def getMinDistance(self, nums: list[int], target: int, start: int) -> int:
        minimum = abs(nums.index(target) - start)
        for i in range(len(nums)):
            if nums[i] == target:
                if abs(i - start) < minimum:
                    minimum = abs(i - start)
        return minimum
```

**Submission Status: Accepted — 72 / 72 test cases passed**

---

## Step-by-Step Explanation

### Step 1 — Initialize the Minimum Distance

```python
minimum = abs(nums.index(target) - start)
```

The `index()` method returns the index of the first occurrence of the target element.

For example:

```python
nums = [5, 2, 3, 4, 5]
target = 5
start = 3
```

The first occurrence of `5` is at index `0`.

```python
nums.index(target)  # 0
```

Therefore:

```python
minimum = abs(0 - 3)
```

Initial minimum distance:

```text
3
```

Since the problem guarantees that the target exists, this initialization always produces a valid distance.

### Step 2 — Traverse the Entire Array

```python
for i in range(len(nums)):
```

The loop visits every index from `0` to `len(nums) - 1`.

Traversing the entire array is important because the closest occurrence of the target may appear either before or after the starting index.

### Step 3 — Identify Target Elements

```python
if nums[i] == target:
```

Only elements matching the target are considered for distance calculations.

All other elements are ignored.

### Step 4 — Compare Distances

```python
if abs(i - start) < minimum:
```

The absolute difference between the current index and the starting index represents the distance.

The calculated distance is compared against the smallest distance encountered so far.

Using `abs()` ensures that the distance is nonnegative regardless of whether the target appears before or after `start`.

### Step 5 — Update the Minimum Distance

```python
minimum = abs(i - start)
```

If the current distance is smaller than the recorded minimum, update the minimum.

Otherwise, preserve the existing value.

### Step 6 — Return the Result

```python
return minimum
```

After checking every occurrence of the target, return the smallest distance found.

---

## Dry Run

**Input:**

```python
nums = [5, 2, 3, 4, 5]
target = 5
start = 3
```

### Initialization

```python
nums.index(target) = 0
minimum = abs(0 - 3)
minimum = 3
```

### Iteration Table

| Index | Current Element | Target Match | Distance | Minimum | Action |
|---:|---:|---|---:|---:|---|
| 0 | 5 | Yes | 3 | 3 | No change |
| 1 | 2 | No | — | 3 | Skip |
| 2 | 3 | No | — | 3 | Skip |
| 3 | 4 | No | — | 3 | Skip |
| 4 | 5 | Yes | 1 | 1 | Update minimum |

### Iteration Breakdown

**Iteration 1 — Index 0**

- Current element: `5`
- Target matches.
- Distance = `abs(0 - 3) = 3`
- Since the distance equals the current minimum, no update is required.

**Iteration 2 — Index 1**

- Current element: `2`
- Target does not match.
- Minimum remains `3`.

**Iteration 3 — Index 2**

- Current element: `3`
- Target does not match.
- Minimum remains `3`.

**Iteration 4 — Index 3**

- Current element: `4`
- Target does not match.
- Minimum remains `3`.

**Iteration 5 — Index 4**

- Current element: `5`
- Target matches.
- Distance = `abs(4 - 3) = 1`
- Since `1 < 3`, update `minimum` to `1`.

### Final Output

```text
1
```

---

## Edge Case — Target Appears Before the Starting Index

**Input:**

```python
nums = [5, 2, 5, 4, 3]
target = 5
start = 3
```

Initial minimum:

```python
minimum = abs(0 - 3)  # 3
```

| Index | Element | Target Match | Distance | Minimum |
|---:|---:|---|---:|---:|
| 0 | 5 | Yes | 3 | 3 |
| 1 | 2 | No | — | 3 |
| 2 | 5 | Yes | 1 | 1 |
| 3 | 4 | No | — | 1 |
| 4 | 3 | No | — | 1 |

**Output:** `1`

This demonstrates why the entire array must be traversed instead of starting the loop at the given `start` index.

---

## Edge Case — Target at the Starting Index

**Input:**

```python
nums = [2, 5, 3, 5, 1]
target = 5
start = 3
```

The target is present at index `3`.

```python
abs(3 - 3)  # 0
```

Zero is the smallest possible absolute distance.

**Output:** `0`

---

## Edge Case — Single Element

**Input:**

```python
nums = [7]
target = 7
start = 0
```

Initial minimum:

```python
minimum = abs(0 - 0)
```

The target is already located at the starting index.

**Output:** `0`

---

## Initial Implementation Challenges

### Challenge 1 — Returning the First Occurrence

An initial approach returned the distance immediately after finding the target.

```python
for i in range(len(nums)):
    if nums[i] == target:
        return abs(i - start)
```

This works when the first occurrence is also the closest occurrence.

However, when the target appears multiple times, the first occurrence may not provide the minimum distance.

For example:

```python
nums = [5, 2, 3, 4, 5]
target = 5
start = 3
```

| Target Index | Distance |
|---:|---:|
| 0 | 3 |
| 4 | 1 |

Returning immediately at index `0` produces `3`, while the correct answer is `1`.

The revised implementation tracks the minimum distance and returns only after the traversal is complete.

### Challenge 2 — Incomplete Traversal

Another implementation used:

```python
for i in range(start, len(nums)):
```

This only examines elements at or after the starting index.

However, the closest target may be located before the starting index.

Changing the traversal to:

```python
for i in range(len(nums)):
```

ensures that every possible target position is considered.

---

## Why the Algorithm Works

The variable `minimum` is initialized with a valid distance to the first occurrence of the target.

During traversal, every index containing the target is examined.

After processing each target occurrence, `minimum` stores the smallest distance among the target occurrences considered so far, including the initial occurrence.

Since the entire array is traversed, no target occurrence is missed.

Consequently, the final value of `minimum` represents the smallest distance between the starting index and any occurrence of the target.

---

## Complexity Analysis

Let `n` represent the number of elements in the array.

### Time Complexity — O(n)

The algorithm performs the following operations:

| Operation | Time Complexity |
|---|---|
| Finding the first target using `index()` | O(n) |
| Initial absolute distance calculation | O(1) |
| Traversing the array | O(n) |
| Comparing elements and distances | O(1) per iteration |
| Returning the result | O(1) |

The overall time complexity is:

`O(n) + O(n) + O(1) = O(n)`

Although `nums.index()` and the explicit loop may both traverse the array, they are consecutive operations rather than nested loops.

Therefore, the overall complexity remains linear.

**Final Time Complexity: O(n)**

### Auxiliary Space Complexity — O(1)

The implementation uses a fixed number of additional variables:

- `minimum`
- Loop index `i`

No additional arrays, dictionaries, or other data structures are created.

The auxiliary memory requirement does not increase with the input size.

**Final Auxiliary Space Complexity: O(1)**

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Submission status | Accepted |
| Test cases passed | 72 / 72 |
| Runtime | 0 ms |
| Runtime beats | 100.00% |
| Memory usage | 19.06 MB |
| Memory beats | 91.99% |
| Language | Python 3 |
| Submission date | December 7, 2026 |
| Submission time | 21:34 |
| Time complexity | O(n) |
| Auxiliary space complexity | O(1) |

The submitted implementation successfully passed all 72 test cases.

The 0 ms runtime is the reported measurement for this submission. It does not imply constant time complexity, and measured performance can vary between executions.

---

## Additional Test Cases

| Input Array | Target | Start | Expected Output | Purpose |
|---|---:|---:|---:|---|
| `[1,2,3,4,5]` | 5 | 3 | 1 | Standard case |
| `[1]` | 1 | 0 | 0 | Single element |
| `[1,1,1,1,1]` | 1 | 2 | 0 | Identical elements |
| `[2,5,3,5,1]` | 5 | 2 | 1 | Equal distances |
| `[5,2,3,4,5]` | 5 | 3 | 1 | Multiple target occurrences |
| `[5,2,5,4,3]` | 5 | 3 | 1 | Closest target before start |
| `[7,2,3,4,5]` | 7 | 4 | 4 | Target at first index |
| `[1,2,3,4,7]` | 7 | 0 | 4 | Target at last index |
| `[5,3,6]` | 5 | 2 | 2 | Target before start |
| `[2,5,3,5,1]` | 5 | 3 | 0 | Target at starting index |

---

## Possible Optimization

The accepted implementation achieves optimal asymptotic time and auxiliary space complexity.

However, the initial call to `nums.index(target)` can perform an additional traversal before the explicit loop begins.

A possible refinement is to initialize the minimum distance with a suitable upper bound and discover the target occurrences during a single traversal.

Another potential improvement is early termination when a distance of zero is discovered, because no smaller absolute distance is possible.

### Comparison

| Metric | Accepted Approach | Possible Refinement |
|---|---|---|
| Time complexity | O(n) | O(n) |
| Auxiliary space | O(1) | O(1) |
| Uses `index()` | Yes | No |
| Explicit traversal | Entire array | Single traversal with possible early termination |
| Additional data structures | None | None |

These refinements may reduce unnecessary operations but do not improve the worst-case asymptotic complexity.

The original accepted implementation is already efficient.

---

## Key Learnings

- Using absolute differences to calculate distances between array indices.
- Maintaining a minimum value during array traversal.
- Using `index()` to identify the first occurrence of an element.
- Distinguishing between an element's value and its index.
- Handling multiple occurrences of the target.
- Understanding the consequences of returning prematurely from a loop.
- Selecting the correct traversal range.
- Considering elements before and after a specified index.
- Using nested conditional statements for filtering and updating values.
- Understanding that consecutive linear operations maintain O(n) time complexity.
- Developing algorithms with constant auxiliary space.
- Identifying edge cases beyond the provided examples.

---

## Related Problems

| Problem | Related Concept |
|---|---|
| #2239 — Find Closest Number to Zero | Absolute distance and minimum tracking |
| #747 — Largest Number At Least Twice of Others | Value and index tracking |
| #2016 — Maximum Difference Between Increasing Elements | Running minimum and difference calculations |
| #121 — Best Time to Buy and Sell Stock | Minimum tracking during traversal |

These problems reinforce the importance of retaining useful information while processing an array instead of repeatedly searching for values.

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Pattern:** Conditional Minimum Tracking  
**Difficulty:** Easy

This problem strengthens minimum-value tracking, conditional traversal, index-based reasoning, and edge-case handling.

---

## Personal Reflection

My initial implementation returned the distance immediately after encountering the first occurrence of the target.

I realized that the target could appear multiple times, meaning that the first occurrence was not necessarily the closest.

I introduced a minimum-distance variable to compare different target positions and preserve the smallest distance.

Another important correction was traversing the entire array instead of beginning at the starting index, since the closest target could appear on either side.

The final implementation successfully passed all test cases while maintaining O(n) time and O(1) auxiliary space complexity.

The main lesson from this problem is that finding a valid result is not always sufficient when the objective is to find the minimum or maximum possible result.

---

## Conclusion

The linear-traversal approach efficiently identifies the closest occurrence of the target element by maintaining the minimum absolute distance during array traversal.

It handles repeated targets, single-element arrays, targets at the starting index, and targets located on either side of the starting position.

**Final Results:**

- Time Complexity: O(n)
- Auxiliary Space Complexity: O(1)
- Runtime: 0 ms
- Runtime Beats: 100.00%
- Memory Usage: 19.06 MB
- Memory Beats: 91.99%
- Status: Accepted — 72 / 72 test cases passed.