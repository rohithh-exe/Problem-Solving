# LeetCode 2389 — Longest Subsequence With Limited Sum

**Difficulty:** Easy  
**Topics:** Array, Sorting, Prefix Sum, Binary Search  
**Language:** Python 3  
**Status:** Accepted

## 1. Problem Overview

Given an integer array `nums` and an array of queries, find the maximum possible length of a subsequence whose sum is less than or equal to each query.

Return an array containing the answers for all queries.

## 2. Approach

I used **Sorting + Prefix Sum + Binary Search** to solve this problem efficiently.

The approach consists of three steps:

1. **Sort the array:** Arrange the numbers in ascending order so that smaller elements can be selected first to maximize the subsequence length.
2. **Build the prefix sum:** Calculate cumulative sums and store them in a separate array.
3. **Answer the queries:** Use Python's `bisect_right()` to find how many prefix sums are less than or equal to each query.

Since the prefix sum array is sorted, binary search allows each query to be answered efficiently.

## 3. Python Solution

```python
from bisect import bisect_right

class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()

        prefix = []
        total = 0

        for num in nums:
            total += num
            prefix.append(total)

        res = []

        for query in queries:
            res.append(bisect_right(prefix, query))

        return res
```

## 4. Dry Run

**Input:**

```python
nums = [4, 5, 2, 1]
queries = [3, 10, 21]
```

**Step 1: Sort the array**

```python
nums = [1, 2, 4, 5]
```

**Step 2: Build the prefix sum array**

| Index | Number | Cumulative Sum |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 2 | 3 |
| 2 | 4 | 7 |
| 3 | 5 | 12 |

```python
prefix = [1, 3, 7, 12]
```

**Step 3: Process the queries**

| Query | Valid prefix sums | Maximum length |
|---:|---|---:|
| 3 | 1, 3 | 2 |
| 10 | 1, 3, 7 | 3 |
| 21 | 1, 3, 7, 12 | 4 |

The `bisect_right()` function returns the insertion position after all values less than or equal to the query. Since the prefix array starts at index zero, this position also gives the required subsequence length.

**Final Output:**

```python
[2, 3, 4]
```

## 5. Complexity Analysis

Let `n` be the length of `nums` and `q` be the number of queries.

| Operation | Time Complexity |
|---|---|
| Sorting | O(n log n) |
| Building prefix sums | O(n) |
| Processing all queries | O(q log n) |
| **Total** | **O(n log n + q log n)** |

**Space Complexity:**
- Prefix sum array: O(n)
- Result array: O(q)
- Total additional space: O(n + q)

## 6. Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 57 / 57 |
| Runtime | 3 ms |
| Runtime Percentile | Beats 98.53% |
| Memory | 19.48 MB |
| Memory Percentile | Beats 55.92% |
| Submission Date | December 28, 2026 |

## 7. Problem-Solving Attribution

**Classification: Solution-assisted**

I requested a complete solution to maintain my daily problem-solving streak. The sorting, prefix sum, and binary search approach was provided as guidance, and I submitted the implementation successfully.

## 8. Key Learnings

- Sorting helps prioritize smaller elements when maximizing the number of selected elements under a sum limit.
- Prefix sums allow cumulative sums to be calculated once and reused.
- `bisect_right()` performs binary search to find the number of prefix sums within a given limit.
- Combining prefix sums with binary search makes multiple range-limit queries more efficient.