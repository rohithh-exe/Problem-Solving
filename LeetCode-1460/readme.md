# 1460. Make Two Arrays Equal by Reversing Subarrays

## Problem Information

| Property | Details |
|---|---|
| Problem Number | 1460 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Hash Table, Frequency Counting |
| Approach | Counter |
| Status | Accepted |
| Date Solved | December 12, 2026 |

[LeetCode Problem](https://leetcode.com/problems/make-two-arrays-equal-by-reversing-subarrays/)

## Problem Statement

Given two integer arrays `target` and `arr` of equal length, determine whether `arr` can be transformed into `target` by reversing any subarray any number of times.

Return `True` if the transformation is possible. Otherwise, return `False`.

## Examples

### Example 1

```python
Input: target = [1, 2, 3, 4], arr = [2, 4, 1, 3]
Output: True
```

Both arrays contain the same elements with the same frequencies, so the transformation is possible.

### Example 2

```python
Input: target = [7], arr = [7]
Output: True
```

Both arrays are already equal.

### Example 3

```python
Input: target = [3, 7, 9], arr = [3, 7, 11]
Output: False
```

The element `9` cannot be obtained by reversing any subarray of `arr`.

## Constraints

- `target.length == arr.length`
- `1 <= target.length <= 1000`
- `1 <= target[i], arr[i] <= 1000`

## Initial Problem Analysis

My initial observation was that reversing a subarray changes only the positions of its elements, not their actual values.

Therefore, performing multiple reversals is unnecessary for determining whether the transformation is possible.

Instead, I decided to compare the elements present in both arrays.

However, comparing only the distinct elements is insufficient because duplicate elements must also occur the same number of times.

For example:

```python
target = [1, 1, 2]
arr = [1, 2, 2]
```

Both arrays contain the distinct values `1` and `2`, but their frequencies are different.

| Element | Target Frequency | Array Frequency |
|---|---:|---:|
| 1 | 2 | 1 |
| 2 | 1 | 2 |

Therefore, the expected output is `False`.

## Approach — Frequency Counting Using Counter

After understanding the importance of element frequencies, I explored Python's `Counter` function from the `collections` module.

`Counter` creates a dictionary-like object containing elements as keys and their frequencies as values.

### Understanding Counter

```python
from collections import Counter

nums = [1, 2, 2, 3, 3, 3]

print(Counter(nums))
```

Output:

```python
Counter({3: 3, 2: 2, 1: 1})
```

The order of elements does not matter when comparing two Counter objects. Only their elements and corresponding frequencies need to match.

This makes Counter suitable for solving this problem.

## Local Implementation

```python
from collections import Counter

target = [1,2,3,4]
arr = [2,4,1,3]

print(Counter(target) == Counter(arr))
```

Output:

```python
True
```

## Algorithm

1. Create a Counter object for the `target` array.
2. Create another Counter object for the `arr` array.
3. Compare both Counter objects.
4. Return `True` if their frequencies match.
5. Otherwise, return `False`.

## Accepted Solution

```python
class Solution:
    def canBeEqual(self, target: list[int], arr: list[int]) -> bool:
        return Counter(target) == Counter(arr)
```

For standalone Python environments, import Counter using:

```python
from collections import Counter
```

## Dry Run

### Input

```python
target = [1, 2, 2, 3]
arr = [2, 3, 2, 1]
```

### Step 1 — Count Target Elements

```python
Counter(target)
```

Result:

```python
{1: 1, 2: 2, 3: 1}
```

### Step 2 — Count Array Elements

```python
Counter(arr)
```

Result:

```python
{2: 2, 3: 1, 1: 1}
```

### Step 3 — Compare Frequencies

| Element | Target Frequency | Array Frequency | Match |
|---|---:|---:|---|
| 1 | 1 | 1 | Yes |
| 2 | 2 | 2 | Yes |
| 3 | 1 | 1 | Yes |

All elements have matching frequencies.

### Final Output

```python
True
```

## Why the Approach Works

Reversing a subarray cannot add, remove, or modify any element.

Therefore, both arrays must contain identical elements with identical frequencies for a transformation to be possible.

Additionally, reversing a subarray of length two is equivalent to swapping two adjacent elements.

Repeated adjacent swaps can produce any permutation of an array.

Consequently, matching element frequencies are both necessary and sufficient for transforming `arr` into `target`.

## Complexity Analysis

### Time Complexity: O(n) Average Case

Let `n` represent the length of each array.

| Operation | Complexity |
|---|---|
| Construct Counter for target | O(n) average |
| Construct Counter for arr | O(n) average |
| Compare both Counter objects | O(n) average |

Overall:

```text
O(n) + O(n) + O(n)
= O(3n)
= O(n)
```

Although the implementation contains only one return statement, Counter internally traverses the arrays to construct their frequency mappings.

### Auxiliary Space Complexity: O(n)

Both Counter objects require additional memory to store element-frequency pairs.

In the general case, if all elements are distinct, each Counter contains `n` entries.

Therefore:

```text
O(n) + O(n)
= O(n)
```

More precisely, auxiliary space is O(k), where `k` represents the number of distinct values across the arrays.

Since the problem restricts element values to the range 1–1000, the number of distinct values is bounded by 1000. Under this fixed-domain assumption, auxiliary space is also bounded by a constant.

## Alternative Approach — Sorting

Another possible approach is to sort both arrays and compare them.

If both arrays contain the same elements with identical frequencies, their sorted representations will be equal.

This approach requires O(n log n) worst-case time complexity.

The Counter approach avoids sorting and directly compares element frequencies in O(n) average time.

## Approach Comparison

| Property | Sorting | Counter |
|---|---|---|
| Time Complexity | O(n log n) | O(n) average |
| Auxiliary Space | O(n) worst case in Python | O(n) general case |
| Handles Duplicates | Yes | Yes |
| Frequency Tracking | Indirect | Direct |
| Input Modification | Depends on implementation | No |
| Implementation Status | Alternative | Accepted |

## Test Cases

| Target | Array | Expected Output |
|---|---|---|
| `[1,2,3,4]` | `[2,4,1,3]` | True |
| `[7]` | `[7]` | True |
| `[3,7,9]` | `[3,7,11]` | False |
| `[1,2,2,3]` | `[2,3,2,1]` | True |
| `[1,1,2]` | `[1,2,2]` | False |
| `[5,5,5]` | `[5,5,5]` | True |
| `[1]` | `[2]` | False |
| `[1,2,3]` | `[3,2,1]` | True |
| `[1000,1]` | `[1,1000]` | True |

### Additional Validation

The Counter-based logic was additionally validated against 7,380 pairs of arrays of lengths 1 through 4, generated using the values 1, 2, and 3.

The results were compared with sorted-array equality.

All generated test cases passed.

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 109/109 |
| Runtime | 4 ms |
| Runtime Percentile | Beats 30.40% |
| Memory Usage | 19.44 MB |
| Memory Percentile | Beats 20.03% |
| Language | Python3 |
| Submission Date | December 12, 2026 |

## Key Learnings

- Identify unnecessary operations before developing an algorithm.
- Understand how reversing elements affects their positions without changing their values.
- Recognize the importance of duplicate element frequencies.
- Understand Python's Counter function and its practical applications.
- Compare arrays independently of element order.
- Analyze the internal operations of built-in Python functions.
- Understand that fewer lines of code do not necessarily imply lower complexity.
- Recognize the difference between constant variables and constant auxiliary memory.
- Use hash-based frequency counting to avoid unnecessary sorting.

## Conclusion

I identified that reversing subarrays does not change their elements or frequencies.

Instead of performing the actual reversals, I used Python's Counter function to compare the frequency distributions of both arrays.

The final solution achieved O(n) average time complexity and successfully passed all 109 LeetCode test cases.