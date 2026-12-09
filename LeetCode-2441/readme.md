# 2441. Largest Positive Integer That Exists With Its Negative

## Problem Information

| Property | Details |
|---|---|
| Problem Number | 2441 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Hash Set, Maximum Tracking |
| Status | Accepted |
| Date Solved | December 9, 2026 |

[LeetCode Problem](https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/)

## Problem Statement

Given an integer array `nums` that does not contain any zeros, find the largest positive integer `k` such that both `k` and `-k` exist in the array.

Return `-1` if no such integer exists.

## Examples

### Example 1

```python
Input: nums = [-1, 2, -3, 3]
Output: 3
```

Explanation: Both `3` and `-3` exist in the array. Therefore, the answer is `3`.

### Example 2

```python
Input: nums = [-1, 10, 6, 7, -7, 1]
Output: 7
```

Explanation: Both `1` and `7` have corresponding negative values. The largest valid integer is `7`.

### Example 3

```python
Input: nums = [-10, 8, 6, 7, -2, -3]
Output: -1
```

Explanation: No positive integer has its corresponding negative value in the array.

## Constraints

- `1 <= nums.length <= 1000`
- `-1000 <= nums[i] <= 1000`
- `nums[i] != 0`

## Approach 1 — Linear Traversal with List Membership

### Initial Implementation

```python
class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        number = -1
        for i in range(len(nums)):
            if -nums[i] in nums and nums[i] > abs(number):
                number = abs(nums[i])
        return number
```

### Initial Logic

1. Initialize `number` to `-1`.
2. Traverse every element of the array.
3. Check whether the negative counterpart exists using the `in` operator.
4. Compare the current element with the largest valid integer found.
5. Update the answer whenever a larger valid integer is found.
6. Return the final answer.

### Debugging and Edge Case

Although the initial implementation passed the sample test cases, it failed when `1` was the largest valid integer.

```python
Input: nums = [-1, 1]
Expected Output: 1
Actual Output: -1
```

The problem occurred in the following condition:

```python
nums[i] > abs(number)
```

Initially:

```python
number = -1
abs(number) = 1
```

When the current element is `1`, the comparison becomes:

```python
1 > 1
```

The condition evaluates to `False`, preventing the valid answer from being stored.

### Correction

Replace the strict greater-than comparison with greater-than-or-equal-to:

```python
nums[i] >= abs(number)
```

Now the condition evaluates to:

```python
1 >= 1
```

This evaluates to `True`, allowing the answer to be updated correctly.

### Corrected Implementation

```python
class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        number = -1
        for i in range(len(nums)):
            if -nums[i] in nums and nums[i] >= abs(number):
                number = abs(nums[i])
        return number
```

### Complexity Analysis

**Time Complexity: O(n²)**

The outer loop traverses `n` elements. The membership operation:

```python
-nums[i] in nums
```

performs a linear search on the list, requiring O(n) time in the worst case.

Therefore:

```text
O(n) × O(n) = O(n²)
```

**Auxiliary Space Complexity: O(1)**

Only a constant amount of additional memory is required.

## Approach 2 — Optimized Hash Set Membership

### Optimization Idea

The primary bottleneck in the previous approach is repeatedly searching the list for the negative counterpart.

A Python set provides O(1) average-time membership checking.

Since this problem only requires checking whether an element exists, a set is sufficient. There is no need to maintain element frequencies or key-value pairs.

### Final Accepted Solution

```python
class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        number = -1
        new = set(nums)
        for i in range(len(nums)):
            if -nums[i] in new and nums[i] >= abs(number):
                number = abs(nums[i])
        return number
```

### Algorithm

1. Initialize `number = -1`.
2. Convert the input array into a set.
3. Traverse the original array.
4. Check whether the negative counterpart exists in the set.
5. Compare the current element with the absolute value of the stored answer.
6. Update the answer if both conditions are satisfied.
7. Return the largest valid positive integer or `-1`.

## Dry Run

### Input

```python
nums = [-1, 10, 6, 7, -7, 1]
```

### Initialization

```python
number = -1
new = {-1, 10, 6, 7, -7, 1}
```

### Iteration

| Index | Current Element | Counterpart Exists | Comparison | Stored Answer |
|---|---:|---|---|---:|
| 0 | -1 | Yes | -1 >= 1: False | -1 |
| 1 | 10 | No | Skipped | -1 |
| 2 | 6 | No | Skipped | -1 |
| 3 | 7 | Yes | 7 >= 1: True | 7 |
| 4 | -7 | Yes | -7 >= 7: False | 7 |
| 5 | 1 | Yes | 1 >= 7: False | 7 |

### Final Output

```python
7
```

## Why the Algorithm Works

The algorithm updates `number` only when the current element has its negative counterpart in the input.

Because `abs(number)` is always positive, negative elements cannot satisfy the comparison.

Every valid positive integer is examined during traversal, and the stored answer never decreases after a valid answer has been found.

Consequently, the final stored value is the largest positive integer whose negative counterpart also exists.

If no valid pair exists, the initial value of `-1` remains unchanged.

## Optimized Complexity Analysis

### Time Complexity: O(n) Average Case

| Operation | Complexity |
|---|---|
| Initialize answer | O(1) |
| Construct set | O(n) average |
| Traverse array | O(n) |
| Set membership per iteration | O(1) average |
| Update answer | O(1) |

Overall average-time complexity:

```text
O(n) + O(n) × O(1)
= O(n)
```

### Auxiliary Space Complexity: O(n)

The additional set may contain up to `n` distinct elements.

Although the algorithm uses only one additional collection, its memory consumption grows with the number of distinct input elements.

Therefore, the conventional input-size-based auxiliary space complexity is O(n).

## Approach Comparison

| Property | List Approach | Hash Set Approach |
|---|---|---|
| Time Complexity | O(n²) | O(n) average |
| Auxiliary Space | O(1) | O(n) |
| Membership Search | O(n) | O(1) average |
| Input Modification | No | No |
| Handles Duplicates | Yes | Yes |
| Correctness | Correct after debugging | Correct |

The optimized approach demonstrates a space-time trade-off: additional memory is used to improve execution efficiency.

## Test Cases

| Input | Expected Output | Result |
|---|---:|---|
| `[-1, 2, -3, 3]` | 3 | Passed |
| `[-1, 10, 6, 7, -7, 1]` | 7 | Passed |
| `[-10, 8, 6, 7, -2, -3]` | -1 | Passed |
| `[-1, 1]` | 1 | Passed |
| `[1, -1]` | 1 | Passed |
| `[1, 1, -1]` | 1 | Passed |
| `[1000, 1, -1]` | 1 | Passed |
| `[5, 5, -5]` | 5 | Passed |
| `[1, 2, 3, 4]` | -1 | Passed |
| `[-4, -3, -2, -1]` | -1 | Passed |
| `[1]` | -1 | Passed |
| `[-1000, 1000]` | 1000 | Passed |

### Additional Validation

Both corrected algorithms were independently tested against an exhaustive collection of 55,986 arrays of lengths 1 through 6, constructed using the values `-3`, `-2`, `-1`, `1`, `2`, and `3`.

Both algorithms matched the reference result for every generated test case.

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 339/339 |
| Runtime | 7 ms |
| Runtime Percentile | Beats 56.27% |
| Memory Usage | 19.14 MB |
| Memory Percentile | Beats 75.34% |
| Language | Python3 |

[Accepted Submission](https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/submissions/2213409193/)

## Key Learnings

- Correctly initialize tracking variables and consider their effect on comparison conditions.
- Understand the difference between strict and inclusive comparisons.
- Identify edge cases that are not covered by sample test cases.
- Recognize that a single visible loop does not necessarily imply O(n) time complexity.
- Account for the internal complexity of membership operations.
- Understand the difference between lists, sets, and dictionaries.
- Recognize that a constant number of variables does not necessarily imply constant auxiliary space.
- Improve algorithm efficiency through appropriate data structure selection.
- Understand the space-time trade-off.

## Conclusion

The initial approach used list membership checking, resulting in O(n²) worst-case time complexity.

After correcting the edge case involving the integer `1`, the algorithm was optimized by replacing list membership with hash set membership.

The final solution achieved O(n) average-time complexity and O(n) auxiliary space complexity, successfully passing all 339 LeetCode test cases.