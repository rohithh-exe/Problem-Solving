# 1389. Create Target Array in the Given Order

## Problem Overview

Given two integer arrays, `nums` and `index`, construct a target array by inserting each element from `nums` at the corresponding position specified in `index`.

Elements already present at or after the insertion position are shifted one position to the right.

Return the constructed target array.

## Problem Information

| Detail | Description |
|---|---|
| Platform | LeetCode |
| Problem Number | 1389 |
| Difficulty | Easy |
| Topic | Array |
| Language | Python 3 |
| Submission Status | Accepted |
| Test Cases Passed | 45/45 |
| Solution Type | [Independent / Reference-assisted / Guided] |

## Approach

I used Python's built-in `insert()` method to construct the target array.

1. Initialize an empty list called `arr`.
2. Use `zip(nums, index)` to iterate through both arrays simultaneously.
3. For each pair, insert the number `n` into `arr` at position `i`.
4. Return the completed target array.

The `insert()` method automatically shifts existing elements to the right when a new element is inserted at an occupied position.

## Step-by-Step Execution

**Input:**

```python
nums = [0, 1, 2, 3, 4]
index = [0, 1, 2, 2, 1]
```

Initially:

```python
arr = []
```

| Step | Number (`n`) | Index (`i`) | Array after insertion |
|---|---:|---:|---|
| 1 | 0 | 0 | `[0]` |
| 2 | 1 | 1 | `[0, 1]` |
| 3 | 2 | 2 | `[0, 1, 2]` |
| 4 | 3 | 2 | `[0, 1, 3, 2]` |
| 5 | 4 | 1 | `[0, 4, 1, 3, 2]` |

**Detailed insertion process:**

**Step 1:** Insert `0` at index `0`.

```python
arr.insert(0, 0)
# [0]
```

**Step 2:** Insert `1` at index `1`.

```python
arr.insert(1, 1)
# [0, 1]
```

**Step 3:** Insert `2` at index `2`.

```python
arr.insert(2, 2)
# [0, 1, 2]
```

**Step 4:** Insert `3` at index `2`.

```python
arr.insert(2, 3)
# [0, 1, 3, 2]
```

Here, the existing element `2` shifts one position to the right.

**Step 5:** Insert `4` at index `1`.

```python
arr.insert(1, 4)
# [0, 4, 1, 3, 2]
```

Here, the existing elements from index `1` onwards shift one position to the right.

**Final Target Array:**

```python
[0, 4, 1, 3, 2]
```

## Python Solution

```python
class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        arr = []

        for n, i in zip(nums, index):
            arr.insert(i, n)

        return arr
```

## Complexity Analysis

**Time Complexity: O(n²)**

- Iterating through both arrays takes O(n) time.
- Each insertion can require shifting existing elements.
- Repeated insertions can result in O(n²) total time.

**Space Complexity: O(n)**

- The target array stores all `n` elements.

## Key Learning

- Practiced iterating through two arrays simultaneously using `zip()`.
- Used Python's `list.insert()` method.
- Understood how insertion at a specific index shifts existing elements.
- Traced how the target array changes after each insertion.
- Analyzed the time complexity of repeated list insertions.

## Submission Result

**Accepted — 45/45 test cases passed.**