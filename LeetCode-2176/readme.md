# 2176. Count Equal and Divisible Pairs in an Array

## Problem Overview

Given a 0-indexed integer array `nums` and an integer `k`, count the pairs of indices `(i, j)` that satisfy all three conditions:

1. `i < j`
2. `nums[i] == nums[j]`
3. `(i * j) % k == 0`

Return the total number of valid pairs.

## Problem Information

| Detail | Description |
|---|---|
| Platform | LeetCode |
| Problem Number | 2176 |
| Difficulty | Easy |
| Topic | Array, Hash Map |
| Language | Python 3 |
| Submission Status | Accepted |
| Test Cases Passed | 238/238 |
| Solution Attribution | [Independent / Reference-assisted / Guided] |

## Approach

I used a dictionary with `defaultdict(list)` to store the previously visited indices of each number.

1. Initialize a counter `cnt` to store the number of valid pairs.
2. Create a dictionary called `indices` to store the indices of previously encountered numbers.
3. Traverse the array using `enumerate()` to get the current index `i` and number `num`.
4. Check the previously stored indices for the same number.
5. For each previous index `j`, check whether `(i * j) % k == 0`.
6. If the condition is satisfied, increment `cnt`.
7. Append the current index `i` to `indices[num]`.
8. Return the total count.

By processing the array from left to right, the dictionary contains only previously visited indices. This avoids comparing elements with different values or checking the same pair twice.

## Python Solution

```python
from collections import defaultdict

class Solution:
    def countPairs(self, nums: list[int], k: int) -> int:
        cnt, indices = 0, defaultdict(list)

        for i, num in enumerate(nums):
            for j in indices[num]:
                if i * j % k == 0:
                    cnt += 1

            indices[num].append(i)

        return cnt
```

## Step-by-Step Execution

**Input:**

```python
nums = [3, 1, 2, 2, 2, 1, 3]
k = 2
```

Initially:

```python
cnt = 0
indices = {}
```

| Current index (`i`) | Number | Previous indices of same number | Valid pairs found | Count |
|---:|---:|---|---|---:|
| 0 | 3 | `[]` | None | 0 |
| 1 | 1 | `[]` | None | 0 |
| 2 | 2 | `[]` | None | 0 |
| 3 | 2 | `[2]` | `(2, 3)` | 1 |
| 4 | 2 | `[2, 3]` | `(2, 4)`, `(3, 4)` | 3 |
| 5 | 1 | `[1]` | None | 3 |
| 6 | 3 | `[0]` | `(0, 6)` | 4 |

### Detailed Pair Checking

**At index 3:**

Current number = `2`

Previous matching index = `2`

```python
(3 * 2) % 2 == 0
```

Valid pair found: `(2, 3)`

Count = `1`

**At index 4:**

Current number = `2`

Previous matching indices = `[2, 3]`

```python
(4 * 2) % 2 == 0  # Valid pair (2, 4)
(4 * 3) % 2 == 0  # Valid pair (3, 4)
```

Count = `3`

**At index 5:**

Current number = `1`

Previous matching index = `1`

```python
(5 * 1) % 2 == 0
```

This condition is false, so the count remains `3`.

**At index 6:**

Current number = `3`

Previous matching index = `0`

```python
(6 * 0) % 2 == 0
```

Valid pair found: `(0, 6)`

Count = `4`

### Final Result

Valid pairs:

```python
(2, 3)
(2, 4)
(3, 4)
(0, 6)
```

Output:

```python
4
```

## Complexity Analysis

**Time Complexity: O(n²) — worst case**

- The outer loop traverses all `n` elements.
- The inner loop checks previously stored indices having the same value.
- When all elements are equal, the number of comparisons can grow quadratically.
- Therefore, the worst-case time complexity is O(n²).

**Space Complexity: O(n)**

- The dictionary stores previously visited indices.
- In the worst case, it stores all `n` indices.

## Key Learning

- Practiced using `enumerate()` to access both index and value.
- Used `defaultdict(list)` to group indices by array values.
- Learned to check only previously encountered matching elements.
- Applied modulo operation to validate divisibility.
- Used a dictionary to avoid unnecessary comparisons between different values.

## Submission Result

**Accepted — 238/238 test cases passed.**