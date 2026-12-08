# LeetCode 2974 — Minimum Number Game

**Difficulty:** Easy  
**Topics:** Array, Sorting, Simulation  
**Language:** Python 3  
**Status:** Accepted  
**Problem Link:** [LeetCode #2974](https://leetcode.com/problems/minimum-number-game/)

## Problem Description

Given a zero-indexed integer array `nums` of even length and an initially empty array `arr`, Alice and Bob play a number game.

In each round:

1. Alice removes the minimum element from `nums`.
2. Bob removes the minimum element from the remaining elements.
3. Bob appends his removed element to `arr`.
4. Alice appends her removed element to `arr`.

The game continues until `nums` becomes empty.

Return the resulting array `arr`.

### Example 1

**Input:**

```python
nums = [5, 4, 2, 3]
```

**Output:**

```python
[3, 2, 5, 4]
```

**Explanation:**

Round 1:
- Alice removes `2`.
- Bob removes `3`.
- Bob appends `3`, followed by Alice appending `2`.
- Result: `[3, 2]`

Round 2:
- Alice removes `4`.
- Bob removes `5`.
- Bob appends `5`, followed by Alice appending `4`.
- Result: `[3, 2, 5, 4]`

### Example 2

**Input:**

```python
nums = [2, 5]
```

**Output:**

```python
[5, 2]
```

**Explanation:**

Alice removes `2`, and Bob removes `5`. Since Bob appends his element first, the resulting array is `[5, 2]`.

---

## Approach — Sorting and Adjacent Pair Swapping

### Idea

Instead of repeatedly searching for the minimum elements and removing them from the array, the entire array can be sorted in ascending order.

After sorting:

- The first element of each consecutive pair represents Alice's selection.
- The second element represents Bob's selection.

Since Bob appends his element before Alice, swapping each adjacent pair produces the required result.

For example:

```python
nums = [5, 4, 2, 3]
```

After sorting:

```python
[2, 3, 4, 5]
```

Swap each consecutive pair:

```text
(2, 3) → (3, 2)
(4, 5) → (5, 4)
```

Final result:

```python
[3, 2, 5, 4]
```

This eliminates the need to explicitly simulate the removal and insertion operations performed by Alice and Bob.

### Algorithm

1. Create a sorted copy of `nums` and store it in `arr`.
2. Traverse the array starting from index `1`.
3. Increment the loop index by `2` during each iteration.
4. Swap the current element with its preceding element.
5. Continue until every adjacent pair has been swapped.
6. Return `arr`.

---

## Python Solution — Accepted Implementation

```python
class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr = sorted(nums)
        for i in range(1,len(nums),2):
            arr[i - 1] , arr[i] = arr[i] , arr[i - 1]
        return arr
```

**Submission Status: Accepted — 804 / 804 test cases passed**

---

## Step-by-Step Explanation

### Step 1 — Sort the Original Array

```python
arr = sorted(nums)
```

The `sorted()` function creates a new list containing all elements in ascending order.

For example:

```python
nums = [5, 4, 2, 3]
arr = [2, 3, 4, 5]
```

Sorting ensures that the minimum elements appear in the exact order in which Alice and Bob would remove them.

The original input array remains unchanged.

### Step 2 — Traverse the Array in Pairs

```python
for i in range(1,len(nums),2):
```

The `range()` function uses three arguments:

| Argument | Value | Purpose |
|---|---|---|
| Start | `1` | Begin at the second element |
| Stop | `len(nums)` | Continue until the end of the array |
| Step | `2` | Move to the next pair |

For an array containing six elements:

```python
range(1, 6, 2)
```

The generated indices are:

```python
[1, 3, 5]
```

These indices represent the second element of each consecutive pair.

| Iteration | `i` | Pair of Indices |
|---:|---:|---|
| 1 | 1 | `(0, 1)` |
| 2 | 3 | `(2, 3)` |
| 3 | 5 | `(4, 5)` |

Since the array length is guaranteed to be even, every element belongs to exactly one pair.

### Step 3 — Swap Adjacent Elements

```python
arr[i - 1] , arr[i] = arr[i] , arr[i - 1]
```

Python supports swapping two values using multiple assignment without explicitly declaring a temporary variable.

For example:

```python
arr = [2, 3, 4, 5]
i = 1
```

Before swapping:

```python
arr[i - 1]  # 2
arr[i]      # 3
```

After swapping:

```python
arr = [3, 2, 4, 5]
```

This places Bob's selected element before Alice's selected element, following the rules of the game.

### Step 4 — Return the Result

```python
return arr
```

After processing all consecutive pairs, the array represents the final result of the number game.

---

## Dry Run

**Input:**

```python
nums = [5, 4, 2, 3]
```

### Initialization

```python
arr = sorted(nums)
```

Result:

```python
arr = [2, 3, 4, 5]
```

Loop:

```python
range(1, 4, 2)
```

Generated indices:

```python
[1, 3]
```

### Iteration Table

| Iteration | `i` | Elements Before Swap | Elements After Swap | Current Array |
|---:|---:|---|---|---|
| Initial | — | — | — | `[2,3,4,5]` |
| 1 | 1 | `(2,3)` | `(3,2)` | `[3,2,4,5]` |
| 2 | 3 | `(4,5)` | `(5,4)` | `[3,2,5,4]` |

### Iteration 1

```python
i = 1
```

Swap:

```python
arr[0], arr[1] = arr[1], arr[0]
```

Array becomes:

```python
[3, 2, 4, 5]
```

### Iteration 2

```python
i = 3
```

Swap:

```python
arr[2], arr[3] = arr[3], arr[2]
```

Array becomes:

```python
[3, 2, 5, 4]
```

### Final Output

```python
[3, 2, 5, 4]
```

---

## Dry Run — Larger Array

**Input:**

```python
nums = [8, 1, 6, 3, 2, 7]
```

After sorting:

```python
arr = [1, 2, 3, 6, 7, 8]
```

| Iteration | Index | Swap | Current Array |
|---:|---:|---|---|
| Initial | — | — | `[1,2,3,6,7,8]` |
| 1 | 1 | `1 ↔ 2` | `[2,1,3,6,7,8]` |
| 2 | 3 | `3 ↔ 6` | `[2,1,6,3,7,8]` |
| 3 | 5 | `7 ↔ 8` | `[2,1,6,3,8,7]` |

**Output:**

```python
[2, 1, 6, 3, 8, 7]
```

---

## Edge Cases

### 1. Minimum Array Length

```python
nums = [2, 5]
```

Only one pair needs to be swapped.

**Output:**

```python
[5, 2]
```

### 2. Duplicate Elements

```python
nums = [4, 4, 2, 2]
```

After sorting:

```python
[2, 2, 4, 4]
```

Swapping identical elements does not change the array.

**Output:**

```python
[2, 2, 4, 4]
```

### 3. Already Sorted Array

```python
nums = [1, 2, 3, 4]
```

Although sorting does not change the order, adjacent pairs must still be swapped.

**Output:**

```python
[2, 1, 4, 3]
```

### 4. Reverse-Sorted Array

```python
nums = [6, 5, 4, 3, 2, 1]
```

After sorting:

```python
[1, 2, 3, 4, 5, 6]
```

**Output:**

```python
[2, 1, 4, 3, 6, 5]
```

### 5. All Elements Are Identical

```python
nums = [5, 5, 5, 5]
```

Sorting and swapping do not change the values.

**Output:**

```python
[5, 5, 5, 5]
```

---

## Why the Algorithm Works

Suppose the sorted array contains the following elements:

```text
a₀ ≤ a₁ ≤ a₂ ≤ a₃ ≤ ... ≤ aₙ₋₁
```

In the first round:

- Alice removes `a₀`.
- Bob removes `a₁`.
- The pair is appended in the order `a₁, a₀`.

In the second round:

- Alice removes `a₂`.
- Bob removes `a₃`.
- The pair is appended in the order `a₃, a₂`.

The same pattern continues for every consecutive pair.

Therefore, the final result must have the following structure:

```text
[a₁, a₀, a₃, a₂, ..., aₙ₋₁, aₙ₋₂]
```

Sorting determines the order of minimum-element selection, and swapping each adjacent pair reproduces the required insertion order.

Since the input length is even, all elements are processed exactly once during the swapping phase.

Thus, sorting followed by adjacent pair swapping correctly reproduces the result of the entire game.

---

## Complexity Analysis

Let `n` represent the number of elements in the input array.

### Time Complexity — O(n log n)

The algorithm performs two primary operations.

#### 1. Sorting

```python
arr = sorted(nums)
```

Python's sorting algorithm requires O(n log n) time in the worst case.

#### 2. Adjacent Pair Swapping

```python
for i in range(1,len(nums),2):
```

The loop executes exactly `n / 2` times.

Each swap requires O(1) time.

Therefore:

```text
O(n / 2) = O(n)
```

#### Total Time Complexity

```text
O(n log n) + O(n)
= O(n log n)
```

Sorting is the dominant operation.

**Final Time Complexity: O(n log n)**

### Auxiliary Space Complexity — O(n)

The `sorted()` function creates a new list containing `n` elements.

```python
arr = sorted(nums)
```

The resulting list requires O(n) space.

Python's sorting algorithm can also require O(n) temporary auxiliary space in the worst case, even when the returned output is excluded from the auxiliary-space calculation.

The loop and swapping operations require only constant additional space.

```text
O(n) + O(n) + O(1) = O(n)
```

**Final Auxiliary Space Complexity: O(n)**

---

## Approach Comparison

### Direct Simulation

A straightforward approach would repeatedly:

1. Find the minimum element for Alice.
2. Remove that element.
3. Find the minimum remaining element for Bob.
4. Remove that element.
5. Append Bob's element followed by Alice's element.

Repeated minimum searches and list removals can require O(n²) time.

### Sorting and Pair Swapping

Sorting determines the complete order of minimum-element selection in advance.

Adjacent pair swapping then produces the result without repeatedly searching for minimum elements.

| Metric | Direct List Simulation | Sorting and Swapping |
|---|---|---|
| Time complexity | O(n²) | O(n log n) |
| Auxiliary space, excluding output | O(1), if input is modified | O(n) worst case |
| Repeated minimum searches | Yes | No |
| Repeated list removals | Yes | No |
| Explicit game simulation | Yes | No |
| Original array preserved | Not necessarily | Yes |
| Scalability | Lower | Better |

The sorting-based approach simplifies the problem while improving theoretical time complexity compared with direct list simulation.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Submission status | Accepted |
| Test cases passed | 804 / 804 |
| Runtime | 1 ms |
| Runtime beats | 79.01% |
| Memory usage | 19.16 MB |
| Memory beats | 62.12% |
| Language | Python 3 |
| Submission date | December 8, 2026 |
| Submission time | 23:52 |
| Time complexity | O(n log n) |
| Auxiliary space complexity | O(n) |

The submitted implementation successfully passed all 804 test cases.

Runtime and memory percentiles may vary between submissions depending on the execution environment. Theoretical complexity provides a more consistent measure of algorithm scalability.

---

## Additional Test Cases

| Input | Expected Output |
|---|---|
| `[5,4,2,3]` | `[3,2,5,4]` |
| `[2,5]` | `[5,2]` |
| `[1,2,3,4]` | `[2,1,4,3]` |
| `[4,4,2,2]` | `[2,2,4,4]` |
| `[6,5,4,3,2,1]` | `[2,1,4,3,6,5]` |
| `[5,5,5,5]` | `[5,5,5,5]` |
| `[8,1,6,3,2,7]` | `[2,1,6,3,8,7]` |
| `[100,1]` | `[100,1]` |
| `[3,1,3,1]` | `[1,1,3,3]` |
| `[10,2,8,4]` | `[4,2,10,8]` |

These cases cover minimum-length arrays, duplicate values, identical elements, sorted arrays, reverse-sorted arrays, and unsorted arrays.

---

## Key Learnings

- Understanding minimum-element selection.
- Recognizing when sorting can replace repeated searches.
- Simplifying a simulation problem into an array transformation.
- Using the three-argument `range()` function.
- Traversing arrays in consecutive pairs.
- Swapping elements using Python's multiple assignment.
- Understanding the relationship between indices and array elements.
- Using input constraints to simplify algorithm design.
- Handling duplicate values without additional conditions.
- Preserving the original array using `sorted()`.
- Recognizing that O(n log n) dominates O(n).
- Analyzing auxiliary memory requirements for sorting operations.

---

## Related Problems

| Problem | Related Concept |
|---|---|
| #1913 — Maximum Product Difference Between Two Pairs | Sorting and extreme-value selection |
| #1464 — Maximum Product of Two Elements in an Array | Selecting maximum values |
| #747 — Largest Number At Least Twice of Others | Sorting and maximum tracking |
| #2099 — Find Subsequence of Length K With the Largest Sum | Sorting and element selection |
| #1470 — Shuffle the Array | Array rearrangement |
| #344 — Reverse String | Element swapping |

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Pattern:** Sorted Element Selection and Pairwise Swapping  
**Supporting Concepts:** Sorting, Simulation, Array Manipulation  
**Difficulty:** Easy

This problem demonstrates how repeated minimum-element selection can be simplified through sorting and how pairwise swapping can replace explicit simulation.

---

## Personal Reflection

The problem initially describes a game involving repeated minimum-element removal and insertion.

However, sorting the array allows the complete sequence of minimum-element selections to be determined in advance.

I recognized that Alice and Bob always select consecutive elements from the sorted array. Since Bob appends his element before Alice, swapping every adjacent pair directly produces the required result.

Using a step size of `2` made it possible to process each pair without unnecessary iterations.

The resulting implementation is concise, preserves the original input, and avoids repeated minimum searches and list removals.

The most important takeaway is that a problem describing multiple operations does not necessarily require those operations to be simulated individually. Identifying the underlying pattern can lead to a simpler and more efficient algorithm.

---

## Conclusion

The sorting and adjacent pair-swapping approach efficiently reproduces the number game without explicitly simulating every removal operation.

The algorithm sorts the array once and performs exactly `n / 2` swaps to construct the required result.

### Final Results

- **Time Complexity:** O(n log n)
- **Auxiliary Space Complexity:** O(n)
- **Runtime:** 1 ms
- **Runtime Beats:** 79.01%
- **Memory Usage:** 19.16 MB
- **Memory Beats:** 62.12%
- **Submission Status:** Accepted
- **Test Cases Passed:** 804 / 804

This problem reinforces the importance of recognizing patterns and simplifying algorithms before implementation.