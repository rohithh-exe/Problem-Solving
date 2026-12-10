# 2529. Maximum Count of Positive Integer and Negative Integer

## Problem Information

| Property | Details |
|---|---|
| Problem Number | 2529 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Counting, Binary Search |
| Status | Accepted |
| Date Solved | December 10, 2026 |

[LeetCode Problem](https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/)

## Problem Statement

Given an array `nums` sorted in non-decreasing order, return the maximum between the number of positive integers and the number of negative integers.

Zero is neither positive nor negative and should not be included in either count.

## Examples

### Example 1

```python
Input: nums = [-2, -1, -1, 1, 2, 3]
Output: 3
```

There are three negative integers and three positive integers. Therefore, the answer is 3.

### Example 2

```python
Input: nums = [-3, -2, -1, 0, 0, 1, 2]
Output: 3
```

There are three negative integers and two positive integers. The zeros are ignored.

### Example 3

```python
Input: nums = [5, 20, 66, 1314]
Output: 4
```

All four elements are positive integers.

## Constraints

- `1 <= nums.length <= 2000`
- `-2000 <= nums[i] <= 2000`
- `nums` is sorted in non-decreasing order.

## Approach — Linear Traversal and Counting

My approach was to maintain two separate counters for positive and negative integers.

Instead of creating separate arrays to store positive and negative elements, I counted them directly while traversing the input array.

After completing the traversal, I returned the maximum of both counters.

## Algorithm

1. Initialize `pos = 0` to count positive integers.
2. Initialize `neg = 0` to count negative integers.
3. Traverse every element of the array.
4. If the current element is less than zero, increment `neg`.
5. Otherwise, if the current element is greater than zero, increment `pos`.
6. Ignore zero values.
7. Return `max(pos, neg)`.

## Accepted Solution

```python
class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        pos = 0
        neg = 0
        for i in range(len(nums)):
            if nums[i] < 0:
                neg += 1
            elif nums[i] > 0:
                pos += 1
        return max(pos,neg)
```

## Dry Run

### Input

```python
nums = [-3, -2, -1, 0, 0, 1, 2]
```

### Initialization

```python
pos = 0
neg = 0
```

### Iteration

| Index | Element | Operation | pos | neg |
|---|---:|---|---:|---:|
| 0 | -3 | Increment neg | 0 | 1 |
| 1 | -2 | Increment neg | 0 | 2 |
| 2 | -1 | Increment neg | 0 | 3 |
| 3 | 0 | Ignore | 0 | 3 |
| 4 | 0 | Ignore | 0 | 3 |
| 5 | 1 | Increment pos | 1 | 3 |
| 6 | 2 | Increment pos | 2 | 3 |

### Final Result

```python
return max(2, 3)
```

### Output

```python
3
```

## Why the Approach Works

Every element belongs to one of three categories:

- Negative integers
- Positive integers
- Zeros

The conditional statements ensure that negative integers increment only the negative counter and positive integers increment only the positive counter.

Zeros satisfy neither condition and are ignored.

After traversing the entire array, both counters contain their respective total counts. Returning the maximum gives the required answer.

## Complexity Analysis

### Time Complexity: O(n)

The algorithm traverses the input array exactly once.

Each comparison and counter increment requires constant time.

| Operation | Complexity |
|---|---|
| Initialize counters | O(1) |
| Traverse array | O(n) |
| Compare elements | O(1) per iteration |
| Increment counters | O(1) per iteration |
| Return maximum | O(1) |

Overall time complexity:

```text
O(n)
```

### Auxiliary Space Complexity: O(1)

The algorithm uses only two counters and a loop variable.

The additional memory required does not increase with the input size.

No additional arrays, sets, or dictionaries are created.

Overall auxiliary space complexity:

```text
O(1)
```

## Edge Cases

| Input | Expected Output | Description |
|---|---:|---|
| `[-2,-1,-1,1,2,3]` | 3 | Equal counts |
| `[-3,-2,-1,0,0,1,2]` | 3 | Multiple zeros |
| `[5,20,66,1314]` | 4 | All positive |
| `[-5,-4,-3,-2]` | 4 | All negative |
| `[0,0,0]` | 0 | All zeros |
| `[0,1]` | 1 | Zero and positive |
| `[-1,0]` | 1 | Negative and zero |
| `[1]` | 1 | Single positive |
| `[-1]` | 1 | Single negative |
| `[0]` | 0 | Single zero |

## Further Optimization — Binary Search

Since the input array is already sorted, I also considered using binary search to avoid traversing every element.

My initial idea was to find zero and calculate the number of elements on its left and right sides.

However, this approach needs to account for two additional conditions:

- The array may contain multiple zeros.
- The array may not contain zero at all.

Instead of searching for a particular zero, binary search can identify the boundaries between negative integers, zeros, and positive integers.

This can potentially reduce the time complexity to O(log n) while maintaining O(1) auxiliary space using iterative binary search.

I plan to implement this optimization when I study binary search in detail.

## Approach Comparison

| Property | Linear Traversal | Binary Search |
|---|---|---|
| Time Complexity | O(n) | O(log n) |
| Auxiliary Space | O(1) | O(1), iterative |
| Requires Sorted Input | No | Yes |
| Implementation Status | Accepted | Planned |

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 170/170 |
| Runtime | 4 ms |
| Runtime Percentile | Beats 11.55% |
| Memory Usage | 19.32 MB |
| Memory Percentile | Beats 66.20% |
| Language | Python3 |
| Submission Date | December 10, 2026 |

## Key Learnings

- Maintaining multiple counters simultaneously.
- Using conditional statements to classify array elements.
- Handling zero values correctly.
- Tracking values without allocating additional collections.
- Analyzing time and auxiliary space complexity.
- Recognizing opportunities to optimize algorithms using sorted input.
- Understanding the limitations of searching for a specific element instead of identifying boundaries.

## Conclusion

I solved this problem using a single traversal with two counters, achieving O(n) time complexity and O(1) auxiliary space complexity.

The solution passed all 170 test cases on the first submission.

A binary search-based optimization can further improve the time complexity, which I will explore while learning the binary search pattern.