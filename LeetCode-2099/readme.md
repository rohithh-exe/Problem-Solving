# LeetCode 2099 — Find Subsequence of Length K With the Largest Sum

**Difficulty:** Easy  
**Topics:** Array, Sorting, Hash Table, Frequency Counting  
**Language:** Python 3  
**Status:** Accepted  
**Problem Link:** [LeetCode #2099](https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum/)

## Problem Description

Given an integer array `nums` and an integer `k`, find a subsequence of length `k` that has the largest possible sum.

Return any valid subsequence satisfying this condition.

A subsequence is formed by removing zero or more elements from the original array without changing the relative order of the remaining elements.

### Example 1

**Input:**

```python
nums = [2, 1, 3, 3]
k = 2
```

**Output:**

```python
[3, 3]
```

**Explanation:**

The subsequence `[3, 3]` has the largest possible sum of `6`.

### Example 2

**Input:**

```python
nums = [-1, -2, 3, 4]
k = 3
```

**Output:**

```python
[-1, 3, 4]
```

**Explanation:**

The three selected elements produce the largest possible sum:

`-1 + 3 + 4 = 6`

Their relative order in the original array is preserved.

### Example 3

**Input:**

```python
nums = [3, 4, 3, 3]
k = 2
```

**Output:**

```python
[3, 4]
```

Another valid output is:

```python
[4, 3]
```

Both subsequences have the maximum possible sum of `7`.

---

## Understanding the Problem

The problem has three important requirements:

1. Select exactly `k` elements.
2. Maximize the sum of the selected elements.
3. Preserve their relative order in the original array.

Selecting the `k` largest elements satisfies the maximum-sum requirement. However, directly returning those elements after sorting may violate the subsequence requirement.

For example:

```python
nums = [-1, -2, 3, 4]
k = 3
```

After sorting in descending order:

```python
[4, 3, -1, -2]
```

The three largest elements are:

```python
[4, 3, -1]
```

Although their sum is correct, this is not a valid subsequence of the original array.

The correct subsequence is:

```python
[-1, 3, 4]
```

Therefore, the problem can be divided into two stages:

- Selecting the required maximum elements.
- Reconstructing the subsequence in its original order.

---

## Approach 1 — Sorting and List-Based Reconstruction

### Idea

The first approach creates a sorted copy of the original array in descending order.

Elements beyond the required length `k` are removed.

The original array is then traversed, and any element present in the selected list is appended to the final subsequence.

After selecting an element, one occurrence is removed from the selected list to avoid collecting more duplicates than required.

### Algorithm

1. Sort `nums` in descending order and store it in `result`.
2. Create an empty list called `final`.
3. Remove elements from the end of `result` until exactly `k` elements remain.
4. Traverse the original array.
5. Check whether the current element exists in `result`.
6. If it exists, append it to `final`.
7. Remove one occurrence of that element from `result`.
8. Return `final`.

### Python Code — Original List-Based Solution

```python
class Solution:
    def maxSubsequence(self, nums: list[int], k: int) -> list[int]:
        result = sorted(nums, reverse=True)
        final = []

        for i in range(k, len(result)):
            result.pop()

        for i in range(len(nums)):
            if nums[i] in result:
                final.append(nums[i])
                result.remove(nums[i])

        return final
```

---

## Step-by-Step Explanation — Approach 1

### Step 1 — Sort the Array

```python
result = sorted(nums, reverse=True)
```

The `sorted()` function creates a new sorted list without modifying the original array.

For example:

```python
nums = [-1, -2, 3, 4]
result = [4, 3, -1, -2]
```

Preserving the original array is necessary for reconstructing the subsequence.

### Step 2 — Select the K Largest Elements

```python
for i in range(k, len(result)):
    result.pop()
```

The `pop()` method removes the last element of the list.

Since `result` is sorted in descending order, the smallest elements are removed first.

For `k = 3`:

```python
result = [4, 3, -1]
```

### Step 3 — Traverse the Original Array

```python
for i in range(len(nums)):
```

Traversing `nums` ensures that selected elements are collected in their original relative order.

### Step 4 — Check Membership

```python
if nums[i] in result:
```

The `in` operator determines whether the current element is one of the selected maximum elements.

### Step 5 — Append the Element

```python
final.append(nums[i])
```

The selected element is added to the final subsequence.

### Step 6 — Remove One Occurrence

```python
result.remove(nums[i])
```

The `remove()` method removes the first occurrence of the specified value.

This ensures that duplicate values are selected only as many times as required.

### Step 7 — Return the Result

```python
return final
```

The final list contains exactly `k` elements with the maximum possible sum while preserving their original order.

---

## Dry Run — List-Based Approach

**Input:**

```python
nums = [-1, -2, 3, 4]
k = 3
```

After sorting:

```python
result = [4, 3, -1, -2]
```

After removing unnecessary elements:

```python
result = [4, 3, -1]
final = []
```

| Iteration | Current Element | Present in Result? | Remaining Result | Final |
|---:|---:|---|---|---|
| 0 | -1 | Yes | `[4, 3]` | `[-1]` |
| 1 | -2 | No | `[4, 3]` | `[-1]` |
| 2 | 3 | Yes | `[4]` | `[-1, 3]` |
| 3 | 4 | Yes | `[]` | `[-1, 3, 4]` |

**Final Output:**

```python
[-1, 3, 4]
```

**Maximum Sum:** `6`

---

## Handling Duplicate Elements

Consider:

```python
nums = [3, 1, 3, 2, 3]
k = 2
```

After selecting the two largest elements:

```python
result = [3, 3]
```

| Current Element | Remaining Result | Final |
|---:|---|---|
| 3 | `[3]` | `[3]` |
| 1 | `[3]` | `[3]` |
| 3 | `[]` | `[3, 3]` |
| 2 | `[]` | `[3, 3]` |
| 3 | `[]` | `[3, 3]` |

Although the original array contains three occurrences of `3`, only two are selected.

**Output:**

```python
[3, 3]
```

This demonstrates the importance of removing an occurrence after selecting it.

---

## Complexity Analysis — Approach 1

Let:

- `n` represent the length of `nums`.
- `k` represent the required subsequence length.

| Operation | Complexity |
|---|---|
| Sorting | O(n log n) |
| Removing unwanted elements using `pop()` | O(n - k) |
| Traversing the original array | O(n) |
| List membership checking | O(k) worst case per check |
| List removal | O(k) worst case per removal |
| Appending an element | O(1) amortized |

### Time Complexity

Although there are only two explicit loops, the second loop contains operations that internally search and modify a list.

Membership checking can require examining up to `k` elements.

Removing an element can require searching for its position and shifting subsequent elements.

The total upper bound is:

`O(n log n + n + nk)`

Simplifying:

`O(n log n + nk)`

Since `k` can be equal to `n`, the worst-case complexity becomes:

`O(n log n + n²) = O(n²)`

**Final Worst-Case Time Complexity: O(n²)**

### Auxiliary Space Complexity

The implementation creates a sorted copy containing up to `n` elements.

The final subsequence contains `k` elements.

Therefore:

**Auxiliary Space Complexity: O(n)**

---

## Limitations of the List-Based Approach

The main bottleneck is:

```python
if nums[i] in result:
    final.append(nums[i])
    result.remove(nums[i])
```

Both membership checking and removal can require linear work.

As the number of selected elements increases, these repeated operations can significantly increase execution time.

A more efficient data structure is required to avoid repeated list searches while still handling duplicate occurrences correctly.

---

# Approach 2 — Dictionary-Based Optimization

## Idea

The optimized approach retains the same overall strategy:

1. Select the `k` largest elements.
2. Traverse the original array.
3. Reconstruct the selected elements in their original order.

The difference is that a frequency dictionary replaces repeated list membership checks and removals.

A dictionary stores each selected element as a key and its remaining occurrence count as the corresponding value.

For example:

```python
result = [5, 5, 3, 2, 2]
```

The corresponding frequency dictionary is:

```python
freq = {5: 2, 3: 1, 2: 2}
```

Dictionary membership checking and value updates take O(1) average time, making subsequence reconstruction more efficient.

---

## Dictionary Concepts Used

### 1. Creating a Dictionary

```python
freq = {}
```

This initializes an empty dictionary.

Unlike a list, a dictionary stores key-value pairs.

### 2. Adding a Key-Value Pair

```python
freq[5] = 1
```

This creates the key `5` with an associated value of `1`.

```python
{5: 1}
```

### 3. Accessing a Value

```python
freq = {5: 2, 3: 1}

print(freq[5])
```

**Output:**

```text
2
```

The expression `freq[5]` accesses the value associated with key `5`.

### 4. Checking Whether a Key Exists

```python
if 5 in freq:
```

The `in` operator checks whether the specified key exists in the dictionary.

It does not search through the dictionary's values.

### 5. Increasing a Frequency

```python
freq[5] += 1
```

For:

```python
freq = {5: 2}
```

The updated dictionary becomes:

```python
{5: 3}
```

### 6. Decreasing a Frequency

```python
freq[5] -= 1
```

This decreases the remaining occurrence count by one.

### 7. Checking Available Occurrences

```python
if i in freq and freq[i] > 0:
```

Two conditions must be satisfied:

- The current element exists as a key.
- Its remaining frequency is greater than zero.

A key may still exist even after its frequency reaches zero.

For example:

```python
freq = {5: 0}
```

Here:

```python
5 in freq       # True
freq[5] > 0     # False
```

Therefore, both conditions are necessary for this implementation.

### 8. Short-Circuit Evaluation

Python evaluates the conditions of `and` from left to right.

In:

```python
if i in freq and freq[i] > 0:
```

If `i in freq` is false, Python does not evaluate `freq[i] > 0`.

This prevents a `KeyError` when the current element is not present in the dictionary.

---

## Algorithm — Optimized Approach

### Phase 1 — Select Maximum Elements

1. Sort the original array in descending order.
2. Remove the smallest elements until exactly `k` elements remain.

### Phase 2 — Build a Frequency Dictionary

1. Create an empty dictionary.
2. Traverse the selected elements.
3. If an element already exists in the dictionary, increase its count.
4. Otherwise, create a new key with a count of `1`.

### Phase 3 — Reconstruct the Subsequence

1. Traverse the original array.
2. Check whether the current element exists in the frequency dictionary.
3. Check whether its remaining count is greater than zero.
4. Append the element to the final subsequence.
5. Decrease its remaining frequency by one.
6. Return the final subsequence.

---

## Python Code — Accepted Optimized Solution

```python
class Solution:
    def maxSubsequence(self, nums: list[int], k: int) -> list[int]:
        result = sorted(nums, reverse=True)
        final = []
        freq = {}

        # Select the k largest elements
        for i in range(k, len(result)):
            result.pop()

        # Count the selected elements
        for i in result:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        # Preserve the original order
        for i in nums:
            if i in freq and freq[i] > 0:
                final.append(i)
                freq[i] -= 1

        return final
```

**Submission Status: Accepted — 49 / 49 test cases passed**

---

## Step-by-Step Explanation — Approach 2

### Step 1 — Initialize the Data Structures

```python
result = sorted(nums, reverse=True)
final = []
freq = {}
```

| Variable | Purpose |
|---|---|
| `nums` | Original array |
| `result` | Selected maximum elements |
| `final` | Final subsequence |
| `freq` | Remaining occurrences of selected elements |

### Step 2 — Remove Unnecessary Elements

```python
for i in range(k, len(result)):
    result.pop()
```

After this loop, `result` contains exactly the `k` largest elements.

### Step 3 — Build the Frequency Dictionary

```python
for i in result:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1
```

If an element is encountered for the first time, its frequency is initialized to `1`.

If it has already been encountered, its frequency is increased.

### Step 4 — Traverse the Original Array

```python
for i in nums:
```

In this loop, `i` represents the actual element rather than its index.

This avoids unnecessary index-based access.

### Step 5 — Check Eligibility

```python
if i in freq and freq[i] > 0:
```

An element is eligible only when it belongs to the selected elements and still has an unused occurrence.

### Step 6 — Append and Decrease Frequency

```python
final.append(i)
freq[i] -= 1
```

The current element is added to the subsequence.

Its frequency is then decreased to prevent selecting more occurrences than required.

This replaces the expensive `result.remove()` operation.

### Step 7 — Return the Final Subsequence

```python
return final
```

The reconstructed subsequence contains exactly `k` elements with the maximum possible sum.

---

## Dry Run — Dictionary-Based Approach

**Input:**

```python
nums = [-1, -2, 3, 4]
k = 3
```

### Phase 1 — Sorting and Selection

After sorting:

```python
result = [4, 3, -1, -2]
```

After removing the smallest element:

```python
result = [4, 3, -1]
```

### Phase 2 — Frequency Counting

Initial dictionary:

```python
freq = {}
```

| Iteration | Current Element | Frequency Dictionary |
|---:|---:|---|
| 1 | 4 | `{4: 1}` |
| 2 | 3 | `{4: 1, 3: 1}` |
| 3 | -1 | `{4: 1, 3: 1, -1: 1}` |

Final frequency dictionary:

```python
freq = {4: 1, 3: 1, -1: 1}
```

### Phase 3 — Subsequence Reconstruction

Initial output:

```python
final = []
```

| Current Element | Available? | Updated Frequency Dictionary | Final |
|---:|---|---|---|
| -1 | Yes | `{4: 1, 3: 1, -1: 0}` | `[-1]` |
| -2 | No | `{4: 1, 3: 1, -1: 0}` | `[-1]` |
| 3 | Yes | `{4: 1, 3: 0, -1: 0}` | `[-1, 3]` |
| 4 | Yes | `{4: 0, 3: 0, -1: 0}` | `[-1, 3, 4]` |

**Final Output:**

```python
[-1, 3, 4]
```

**Maximum Sum:** `6`

---

## Dry Run — Dictionary Handling of Duplicates

**Input:**

```python
nums = [3, 1, 3, 2, 3]
k = 2
```

After selecting the two largest elements:

```python
result = [3, 3]
```

After frequency counting:

```python
freq = {3: 2}
```

| Current Element | Remaining Frequency Before Selection | Action | Final |
|---:|---:|---|---|
| 3 | 2 | Append and decrease | `[3]` |
| 1 | Not present | Skip | `[3]` |
| 3 | 1 | Append and decrease | `[3, 3]` |
| 2 | Not present | Skip | `[3, 3]` |
| 3 | 0 | Skip | `[3, 3]` |

Final dictionary:

```python
freq = {3: 0}
```

**Output:**

```python
[3, 3]
```

The final occurrence of `3` is skipped because its remaining frequency is zero.

---

## Initial Implementation Challenges

### Challenge 1 — Losing the Original Order

Initially, sorting and selecting the largest elements produced:

```python
[4, 3, -1]
```

However, the required subsequence was:

```python
[-1, 3, 4]
```

This was resolved by traversing the original array instead of returning the sorted selection directly.

### Challenge 2 — Using `index()` With Duplicate Elements

The `index()` method returns only the first occurrence of a specified value.

For example:

```python
nums = [3, 1, 3, 2]

print(nums.index(3))
```

**Output:**

```text
0
```

Repeated calls to `nums.index(3)` return the same first index unless the search range or list is changed.

Therefore, using `index()` alone is not sufficient to distinguish duplicate occurrences.

### Challenge 3 — Modifying a List During Indexed Traversal

Removing elements from a list while iterating over its original index range can cause elements to shift and eventually produce an `IndexError`.

The corrected approach keeps `nums` unchanged and creates a separate output list.

### Challenge 4 — Distinguishing Membership From Frequency

Checking whether a key exists does not guarantee that its remaining frequency is positive.

For example:

```python
freq = {3: 0}
```

Although `3 in freq` returns `True`, another occurrence of `3` should not be selected.

The additional frequency condition resolves this issue.

### Challenge 5 — Distinguishing Indices From Values

For an indexed loop:

```python
for i in range(len(nums)):
```

The variable `i` represents an index.

To update the frequency of the current element, the correct expression is:

```python
freq[nums[i]] -= 1
```

For direct element traversal:

```python
for i in nums:
```

The variable `i` represents the element itself.

Therefore:

```python
freq[i] -= 1
```

Understanding this distinction is essential when using dictionaries for array frequency counting.

---

## Why the Algorithm Works

### Maximum Sum

The maximum possible sum of exactly `k` elements is obtained by selecting the `k` largest values from the array.

If a selected value is smaller than an unselected value, replacing it with the larger value increases the sum.

Therefore, choosing the `k` largest elements guarantees the maximum possible sum.

### Original Order

Traversing `nums` from left to right ensures that every appended element follows the relative order of the original array.

Consequently, the resulting list is a valid subsequence.

### Correct Number of Occurrences

The frequency dictionary records the required number of occurrences of every selected element.

Each time an element is appended, its frequency decreases by one.

No element can be selected more times than its initial frequency.

Since the selected elements were obtained from the original array, all required occurrences are available.

The resulting subsequence therefore contains exactly `k` elements.

Together, these properties establish the correctness of the algorithm.

---

## Complexity Analysis — Optimized Approach

Let:

- `n` represent the length of the original array.
- `k` represent the required subsequence length.
- `u` represent the number of distinct selected elements.

### Time Complexity

| Operation | Complexity |
|---|---|
| Sorting the array | O(n log n) |
| Removing unwanted elements | O(n - k) |
| Building the frequency dictionary | O(k) average |
| Traversing the original array | O(n) |
| Dictionary membership checking | O(1) average per check |
| Dictionary frequency update | O(1) average per update |
| Appending elements | O(k) total amortized |

The total complexity is:

`O(n log n) + O(n - k) + O(k) + O(n)`

Since `k <= n`:

`O(n log n) + O(n) = O(n log n)`

**Final Time Complexity: O(n log n), assuming average-case dictionary operations.**

Sorting is the dominant operation.

### Auxiliary Space Complexity

The implementation uses:

- A sorted copy of the original array: O(n).
- A frequency dictionary: O(u), where `u <= k`.
- A final subsequence: O(k).
- A fixed number of additional variables: O(1).

Even when the returned output is excluded from auxiliary space, the sorted copy requires O(n) space.

**Final Auxiliary Space Complexity: O(n)**

---

## Why Three Loops Can Be Faster Than Two Loops

The original implementation contains two explicit loops, while the optimized implementation contains three.

However, counting explicit loops alone does not determine algorithm efficiency.

The operations performed inside each loop must also be considered.

### Original Approach

```python
for i in range(len(nums)):
    if nums[i] in result:
        final.append(nums[i])
        result.remove(nums[i])
```

The outer traversal is O(n), but list membership and removal can each require O(k) work.

This results in:

`O(n × k)`

In the worst case, when `k = n`:

`O(n²)`

### Optimized Approach

```python
for i in nums:
    if i in freq and freq[i] > 0:
        final.append(i)
        freq[i] -= 1
```

Dictionary membership checking and updates take O(1) average time.

Therefore, the reconstruction loop takes O(n) average time.

The extra frequency-counting loop takes O(k) average time.

Both loops are consecutive rather than nested:

`O(k) + O(n) = O(n)`

The additional loop reduces the overall work by replacing expensive repeated operations with cheaper dictionary operations.

---

## Approach Comparison

| Metric | List-Based Approach | Dictionary-Based Approach |
|---|---|---|
| Time complexity | O(n²) worst case | O(n log n) with average-case hashing |
| Auxiliary space | O(n) | O(n) |
| Sorting | Required | Required |
| Explicit loops | 2 | 3 |
| Membership checking | O(k) worst case | O(1) average |
| Consuming an occurrence | O(k) worst case | O(1) average |
| Duplicate handling | List removal | Frequency counting |
| Original array modified | No | No |
| Preserves relative order | Yes | Yes |
| LeetCode submission | Not recorded | Accepted |

The dictionary-based implementation improves time complexity without increasing the asymptotic auxiliary space requirement.

---

## LeetCode Submission Results

The following performance metrics belong to the accepted dictionary-based implementation.

| Metric | Result |
|---|---|
| Submission status | Accepted |
| Test cases passed | 49 / 49 |
| Runtime | 2 ms |
| Runtime beats | 87.09% |
| Memory usage | 19.18 MB |
| Memory beats | 96.24% |
| Language | Python 3 |
| Submission date | December 7, 2026 |
| Submission time | 22:36 |
| Time complexity | O(n log n) with average-case hashing |
| Auxiliary space complexity | O(n) |

The submitted implementation successfully passed all 49 test cases.

Runtime and memory percentiles can fluctuate between submissions. The theoretical complexity describes how the algorithm scales as the input size increases.

---

## Additional Test Cases

| Input Array | K | Valid Expected Output | Maximum Sum |
|---|---:|---|---:|
| `[2,1,3,3]` | 2 | `[3,3]` | 6 |
| `[-1,-2,3,4]` | 3 | `[-1,3,4]` | 6 |
| `[5,1,4,2]` | 2 | `[5,4]` | 9 |
| `[3,1,5,2,4]` | 3 | `[3,5,4]` | 12 |
| `[-5,-2,-1,-3]` | 2 | `[-2,-1]` | -3 |
| `[7]` | 1 | `[7]` | 7 |
| `[3,1,3,2,3]` | 2 | `[3,3]` | 6 |
| `[5,5,5,5]` | 3 | `[5,5,5]` | 15 |
| `[1,2,3,4]` | 4 | `[1,2,3,4]` | 10 |
| `[4,1,7,2]` | 1 | `[7]` | 7 |
| `[0,-1,0,-2]` | 2 | `[0,0]` | 0 |
| `[-3,-2,-1]` | 3 | `[-3,-2,-1]` | -6 |

These cases cover duplicate elements, negative numbers, zeros, single-element arrays, selecting the entire array, and selecting only one element.

---

## Further Optimization Opportunities

The current implementation uses sorting followed by repeated `pop()` operations to select the required elements.

The selection stage could be simplified using slicing or by counting only the first `k` elements of the sorted array.

Other approaches worth studying include:

- Sorting elements together with their original indices.
- Using a heap to select the largest `k` elements.
- Using selection algorithms to identify the required largest values.
- Using Python's `collections.Counter` for concise frequency counting.

These approaches introduce additional techniques that can be explored after mastering sorting, dictionaries, and frequency-based reconstruction.

---

## Key Learnings

- Understanding the difference between a subsequence and a sorted selection.
- Selecting multiple maximum elements.
- Preserving the relative order of array elements.
- Handling duplicate values correctly.
- Understanding the limitations of `index()`.
- Avoiding unsafe list modifications during traversal.
- Using list membership, `append()`, and `remove()`.
- Creating and accessing Python dictionaries.
- Understanding dictionary keys and values.
- Implementing frequency counting.
- Increasing and decreasing dictionary frequencies.
- Understanding short-circuit evaluation.
- Distinguishing array indices from actual values.
- Replacing linear searches with average constant-time dictionary lookups.
- Analyzing the complexity of operations hidden inside loops.
- Understanding why additional loops can improve algorithm efficiency.
- Optimizing an O(n²) solution to O(n log n).

---

## Related Problems

| Problem | Related Concept |
|---|---|
| #747 — Largest Number At Least Twice of Others | Maximum value tracking |
| #1913 — Maximum Product Difference Between Two Pairs | Selecting extreme values |
| #1464 — Maximum Product of Two Elements in an Array | Selecting multiple maximum values |
| #217 — Contains Duplicate | Membership checking |
| #1512 — Number of Good Pairs | Frequency-based reasoning |
| #1207 — Unique Number of Occurrences | Dictionary frequency counting |

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Pattern:** Maximum Element Selection and Order Preservation  
**Supporting Concept:** Hashing and Frequency Counting  
**Difficulty:** Easy

This problem connects array manipulation, sorting, duplicate handling, and dictionary fundamentals.

It demonstrates how choosing an appropriate data structure can improve algorithm efficiency while preserving the original problem-solving strategy.

---

## Personal Reflection

My initial approach was to sort the array in descending order and remove the unnecessary elements to obtain the `k` largest values.

Although this correctly maximized the sum, it did not preserve the original order required for a subsequence.

The next improvement was to traverse the original array and collect only the selected values. Removing each selected occurrence from the result list also handled duplicate elements correctly.

The list-based implementation was logically correct, but repeated membership searches and removals made it inefficient in the worst case.

The dictionary-based approach introduced frequency counting as an alternative to repeated list operations.

Understanding how dictionaries store keys and values, maintain occurrence counts, and support efficient membership checking was an important part of this problem.

Another significant takeaway was that the number of explicit loops does not determine the overall time complexity. The cost of the operations performed inside each loop must also be considered.

The optimized implementation successfully passed all test cases while improving the time complexity from O(n²) to O(n log n).

---

## Conclusion

The original list-based solution establishes correctness by selecting the largest elements and reconstructing their original order.

The optimized dictionary-based solution achieves the same result while avoiding repeated linear searches and list removals.

### Optimization Achieved

- **Time Complexity:** O(n²) → O(n log n)
- **Auxiliary Space Complexity:** O(n) → O(n)
- **Membership Checking:** O(k) → O(1) average
- **Duplicate Handling:** List removal → Frequency counting
- **Final Submission:** Accepted — 49 / 49 test cases passed
- **Runtime:** 2 ms
- **Runtime Beats:** 87.09%
- **Memory Usage:** 19.18 MB
- **Memory Beats:** 96.24%

The main takeaway is that selecting the right data structure can significantly improve algorithm performance without changing the fundamental problem-solving approach.