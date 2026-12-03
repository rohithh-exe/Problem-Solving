# LeetCode 747 — Largest Number At Least Twice of Others

**Difficulty:** Easy  
**Topics:** Array, Searching, Sorting  
**Language:** Python 3  
**Problem:** [LeetCode #747](https://leetcode.com/problems/largest-number-at-least-twice-of-others/)

## Problem Description

Given an integer array `nums`, find the largest element.

If the largest element is at least twice as large as every other element, return its index.

Otherwise, return `-1`.

The problem guarantees that the largest element is unique.

### Example 1

**Input:**
```python
nums = [3, 6, 1, 0]
```

**Output:**
```text
1
```

**Explanation:** The largest element is `6`, at index `1`. It is at least twice every other element.

### Example 2

**Input:**
```python
nums = [1, 2, 3, 4]
```

**Output:**
```text
-1
```

**Explanation:** The largest element is `4`, but it is not at least twice `3`.

### Example 3

**Input:**
```python
nums = [7]
```

**Output:**
```text
0
```

**Explanation:** Since there is only one element, its index is `0`.

---

## Approach 1 — Sorting-Based Solution

### Idea

My first approach uses sorting to identify the largest element and verify whether it is at least twice every other element.

The original array is preserved so the correct index can be returned.

### Algorithm

1. Create a sorted copy of the input array.
2. Initialize a variable `result` to track whether the condition is satisfied.
3. Traverse the sorted array, excluding the largest element.
4. Compare each element multiplied by `2` against the maximum.
5. Return the maximum's original index if the final condition is satisfied.
6. Handle the single-element case separately.
7. Otherwise, return `-1`.

Because the array is sorted, the final comparison is against the second-largest element. If that comparison succeeds, the maximum must also satisfy the condition for every smaller element.

### Python Code — Accepted Submission

```python
class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        sortarray = sorted(nums)
        result = 0

        for i in range(len(sortarray) - 1):
            if sortarray[i] * 2 <= sortarray[-1]:
                result = 1
            else:
                result = 0

        if result == 1:
            return nums.index(max(nums))
        elif len(sortarray) == 1:
            return 0
        else:
            return -1
```

### Dry Run

**Input:**

```python
nums = [3, 6, 1, 0]
```

After sorting:

```python
sortarray = [0, 1, 3, 6]
```

| Iteration | Current element | Comparison | Result |
|---|---|---|---|
| 0 | 0 | `0 * 2 <= 6` → True | 1 |
| 1 | 1 | `1 * 2 <= 6` → True | 1 |
| 2 | 3 | `3 * 2 <= 6` → True | 1 |

Since `result == 1`, the function returns:

```python
nums.index(max(nums))  # 1
```

**Output:** `1`

### Complexity Analysis

**Time Complexity: O(n log n)**

- Sorting takes O(n log n).
- Traversing the sorted array takes O(n).
- Finding the maximum and its index takes O(n).

Overall:

\[
O(n\log n)+O(n)+O(n)=O(n\log n)
\]

**Auxiliary Space Complexity: O(n)**

`sorted(nums)` creates a new list containing `n` elements.

---

## Approach 2 — Optimized Linear-Time Solution

### Idea

The optimized approach avoids sorting entirely.

Instead, it finds the maximum element directly through traversal and checks whether the maximum satisfies the required condition.

A repetition counter is used to detect whether the maximum value occurs more than once, making the implementation robust even for arrays with duplicate maximum values.

### Algorithm

**Phase 1 — Find the maximum**

1. Initialize `maximum` with the first element.
2. Initialize `repeat` to `0`.
3. Traverse the array starting from index `1`.
4. If the current element is greater than `maximum`, update `maximum` and reset `repeat`.
5. If the current element equals `maximum`, increment `repeat`.
6. If `repeat > 0` after traversal, return `-1`.

**Phase 2 — Validate the condition**

1. Traverse the array again.
2. Skip elements equal to the maximum.
3. For every other element, check whether twice its value exceeds the maximum.
4. If any element violates the condition, return `-1`.
5. Otherwise, return the maximum element's original index.

### Python Code — Optimized Implementation

```python
class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        maximum = nums[0]
        result = 0
        repeat = 0

        for i in range(1, len(nums)):
            if nums[i] > maximum:
                maximum = nums[i]
                repeat = 0
            elif nums[i] == maximum:
                repeat += 1

        if repeat > 0:
            return -1

        for i in range(len(nums)):
            if nums[i] == maximum:
                continue
            elif nums[i] * 2 > maximum:
                result = -1
                break
            else:
                result = 1

        if result == -1:
            return -1
        elif len(nums) == 1:
            return 0
        else:
            return nums.index(maximum)
```

### Dry Run

**Input:**

```python
nums = [3, 6, 1, 0]
```

**Initial values:**

```python
maximum = 3
result = 0
repeat = 0
```

#### Phase 1 — Maximum Tracking

| Index | Current value | Action | Maximum | Repeat |
|---|---|---|---|---|
| 1 | 6 | Update maximum | 6 | 0 |
| 2 | 1 | No change | 6 | 0 |
| 3 | 0 | No change | 6 | 0 |

Final maximum: `6`

Since `repeat == 0`, continue to validation.

#### Phase 2 — Condition Validation

| Index | Value | Condition | Result |
|---|---|---|---|
| 0 | 3 | `3 * 2 > 6` → False | 1 |
| 1 | 6 | Equal to maximum → Skip | 1 |
| 2 | 1 | `1 * 2 > 6` → False | 1 |
| 3 | 0 | `0 * 2 > 6` → False | 1 |

The condition is satisfied.

```python
return nums.index(maximum)
```

**Output:** `1`

### Edge Case — Single Element

```python
nums = [7]
```

The first loop does not execute.

The second loop skips the maximum element.

The single-element condition returns `0`.

### Additional Case — Repeated Maximum

```python
nums = [5, 10, 10]
```

During maximum tracking:

- The first `10` becomes the new maximum.
- The second `10` increments `repeat`.
- Since `repeat > 0`, the function returns `-1`.

### Complexity Analysis

**Time Complexity: O(n)**

The implementation performs:

- One traversal to identify the maximum: O(n).
- One traversal to validate the condition: O(n).
- One search for the maximum's original index: O(n).

Therefore:

\[
O(n)+O(n)+O(n)=O(n)
\]

**Auxiliary Space Complexity: O(1)**

Only a fixed number of variables are used:

- `maximum`
- `result`
- `repeat`
- Loop index `i`

No additional array is created.

Therefore, the auxiliary space complexity is **O(1)**.

---

## Performance Comparison

| Metric | Sorting Approach | Optimized Approach |
|---|---|---|
| Time complexity | O(n log n) | O(n) |
| Auxiliary space | O(n) | O(1) |
| Uses sorting | Yes | No |
| Array traversals | One after sorting | Two, plus index lookup |
| Handles single element | Yes | Yes |
| Handles repeated maximum | Yes | Yes |
| LeetCode submission | Accepted | Not submitted |

The optimized approach improves the theoretical time and space complexity by eliminating sorting and the additional array.

---

## LeetCode Submission Results

The following results belong to the original sorting-based solution.

| Metric | Result |
|---|---|
| Status | Accepted |
| Test cases passed | 231 / 231 |
| Runtime | 0 ms |
| Runtime beats | 100.00% |
| Memory usage | 19.11 MB |
| Memory beats | 61.00% |
| Submission date | December 3, 2026 |

The optimized version was developed and reviewed separately but has not been submitted to LeetCode.

**Note:** A 0 ms runtime measurement does not imply O(1) time complexity. Theoretical complexity is determined by how the algorithm scales with input size.

---

## Test Cases

| Input | Expected Output |
|---|---|
| `[3, 6, 1, 0]` | `1` |
| `[1, 2, 3, 4]` | `-1` |
| `[7]` | `0` |
| `[0, 0, 3, 0]` | `2` |
| `[1, 2, 4, 8]` | `3` |
| `[8, 1, 2, 3]` | `0` |
| `[1, 5, 2, 3, 8]` | `-1` |
| `[10, 5, 2, 1]` | `0` |
| `[2, 1]` | `0` |
| `[1, 0]` | `0` |

---

## Key Learnings

1. **Maximum tracking:** Finding the maximum element does not require sorting.
2. **Original index preservation:** The position of the maximum can be retrieved from the original array.
3. **Duplicate handling:** A counter can track repeated occurrences of the current maximum.
4. **Counter resetting:** When a larger maximum is discovered, previous repetitions become irrelevant.
5. **Early termination:** Returning immediately when a condition fails avoids unnecessary work.
6. **Edge-case handling:** Single-element arrays require special consideration.
7. **Complexity optimization:** Replacing sorting with linear traversal improves time complexity.
8. **Space optimization:** Avoiding a sorted copy reduces auxiliary space from O(n) to O(1).
9. **Performance interpretation:** Submission runtime percentiles and algorithmic complexity measure different things.

---

## Conclusion

This problem demonstrates two approaches to solving the same array-searching task.

The first approach uses sorting to simplify comparisons and was successfully submitted to LeetCode.

The second approach eliminates sorting, tracks the maximum directly, handles repeated maximum values, and validates the condition using linear traversal.

The optimization improves the algorithm from **O(n log n) time and O(n) auxiliary space** to **O(n) time and O(1) auxiliary space**.

The main takeaway is that sorting is not always necessary when a problem only requires identifying and comparing a maximum value.